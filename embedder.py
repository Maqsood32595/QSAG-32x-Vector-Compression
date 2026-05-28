import os
import sys
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import time

app = FastAPI(title="QSAG Local Embedder Core", version="1.0.0")

# Setup absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, 'model')
DATABASE_PATH = os.path.join(BASE_DIR, 'database.bin')

# Load Tokenizer
tokenizer_path = os.path.join(MODEL_DIR, 'tokenizer.json')
if not os.path.exists(tokenizer_path):
    print(f"Error: Tokenizer file not found at {tokenizer_path}. Run setup_onnx.py first.")
    sys.exit(1)
tokenizer = Tokenizer.from_file(tokenizer_path)

# Load ONNX model session
model_path = os.path.join(MODEL_DIR, 'model.onnx')
if not os.path.exists(model_path):
    print(f"Error: ONNX model file not found at {model_path}. Run setup_onnx.py first.")
    sys.exit(1)

# CPU Execution Provider is standard and highly portable
session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])

# Import squeezer native Rust module
# This will be compiled and linked in the virtual environment via maturin
try:
    import squeezer
except ImportError:
    print("Warning: Native squeezer Rust module not yet compiled or imported. Ingestion and Query will require compilation first.")
    squeezer = None

# Input validation models
class EmbedRequest(BaseModel):
    text: str

class IngestRequest(BaseModel):
    id: str
    text: str

class QueryRequest(BaseModel):
    query: str
    top_k: int = 5

def compute_embedding(text: str) -> list[float]:
    """
    Tokenizes input text, executes ONNX inference, and performs mean pooling + L2 normalization.
    Recreates the exact output of Xenova/all-MiniLM-L6-v2.
    """
    encoded = tokenizer.encode(text)
    
    # Restrict sequence length to model maximum if needed
    input_ids = np.array([encoded.ids], dtype=np.int64)
    attention_mask = np.array([encoded.attention_mask], dtype=np.int64)
    token_type_ids = np.array([encoded.type_ids], dtype=np.int64)
    
    inputs = {
        'input_ids': input_ids,
        'attention_mask': attention_mask,
        'token_type_ids': token_type_ids
    }
    
    outputs = session.run(None, inputs)
    
    # MiniLM shape: (batch_size, sequence_length, hidden_size)
    last_hidden_state = outputs[0]
    
    # Mean Pooling
    input_mask_expanded = np.expand_dims(attention_mask, -1).astype(float)
    sum_embeddings = np.sum(last_hidden_state * input_mask_expanded, axis=1)
    sum_mask = np.clip(input_mask_expanded.sum(axis=1), a_min=1e-9, a_max=None)
    embedding = sum_embeddings / sum_mask
    
    # L2 Normalization
    norm = np.linalg.norm(embedding, ord=2, axis=1, keepdims=True)
    normalized_embedding = embedding / norm
    
    return normalized_embedding[0].tolist()

@app.post("/embed")
async def embed_endpoint(request: EmbedRequest):
    try:
        t0 = time.perf_counter_ns()
        vector = compute_embedding(request.text)
        duration_us = (time.perf_counter_ns() - t0) / 1000.0
        return {
            "vector": vector,
            "dimensions": len(vector),
            "duration_us": duration_us
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ingest")
async def ingest_endpoint(request: IngestRequest):
    if squeezer is None:
        raise HTTPException(status_code=503, detail="Rust squeezer engine is not compiled yet.")
    
    try:
        t0 = time.perf_counter_ns()
        
        # 1. Compute 384d float embedding
        vector = compute_embedding(request.text)
        
        # 2. Call Rust squeezer to quantize float vector to 48 bytes
        packed_vector = squeezer.quantize(vector)
        
        # 3. Call Rust squeezer to package binary record
        record_bytes = squeezer.pack_record(request.id, packed_vector, request.text)
        
        # 4. Append record to database file
        with open(DATABASE_PATH, "ab") as db_file:
            db_file.write(bytes(record_bytes))
            
        duration_us = (time.perf_counter_ns() - t0) / 1000.0
        
        return {
            "status": "success",
            "id": request.id,
            "vector_bytes_size": len(packed_vector),
            "total_record_bytes_size": len(record_bytes),
            "duration_us": duration_us
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/query")
async def query_endpoint(request: QueryRequest):
    if squeezer is None:
        raise HTTPException(status_code=503, detail="Rust squeezer engine is not compiled yet.")
    
    if not os.path.exists(DATABASE_PATH):
        return {"results": [], "query_duration_us": 0}
        
    try:
        t0 = time.perf_counter_ns()
        
        # 1. Get embedding for search query
        query_vector = compute_embedding(request.query)
        
        # 2. Quantize the query vector
        query_packed = squeezer.quantize(query_vector)
        
        # 3. Load full binary database into memory
        with open(DATABASE_PATH, "rb") as db_file:
            db_bytes = db_file.read()
            
        # 4. Run native zero-deserialization POPCNT Hamming search in Rust
        raw_results = squeezer.search_database(query_packed, db_bytes, request.top_k)
        
        duration_us = (time.perf_counter_ns() - t0) / 1000.0
        
        # Format results: raw_results is a list of tuples: (uuid_str, distance, text)
        results = []
        for uuid_str, distance, text in raw_results:
            results.append({
                "id": uuid_str,
                "hamming_distance": distance,
                "bit_density": round((1.0 - (distance / 384.0)) * 100, 2), # % similarity
                "text": text
            })
            
        return {
            "results": results,
            "query_duration_us": duration_us
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
async def stats_endpoint():
    try:
        if not os.path.exists(DATABASE_PATH):
            return {
                "records_count": 0,
                "file_size_bytes": 0,
                "compressed_vectors_size_bytes": 0,
                "original_vectors_size_bytes": 0,
                "compression_ratio": 0,
                "rust_engine_loaded": squeezer is not None
            }
            
        file_size = os.path.getsize(DATABASE_PATH)
        records_count = 0
        original_vectors_size = 0
        compressed_vectors_size = 0
        
        with open(DATABASE_PATH, "rb") as db_file:
            data = db_file.read()
            
        offset = 0
        packed_size = 48  # XenovaMiniLM (384 / 8)
        record_header_size = 16 + packed_size + 4
        
        while offset + record_header_size <= len(data):
            len_start = offset + 16 + packed_size
            text_len = int.from_bytes(data[len_start:len_start+4], byteorder='little')
            records_count += 1
            original_vectors_size += 384 * 4  # 384 float dimensions * 4 bytes = 1536 bytes
            compressed_vectors_size += packed_size  # 48 bytes
            
            offset = len_start + 4 + text_len
            
        compression_ratio = (original_vectors_size / max(1, compressed_vectors_size)) if records_count > 0 else 0
        
        return {
            "records_count": records_count,
            "file_size_bytes": file_size,
            "compressed_vectors_size_bytes": compressed_vectors_size,
            "original_vectors_size_bytes": original_vectors_size,
            "compression_ratio": round(compression_ratio, 2),
            "rust_engine_loaded": squeezer is not None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset")
async def reset_endpoint():
    try:
        if os.path.exists(DATABASE_PATH):
            os.remove(DATABASE_PATH)
        return {"status": "success", "message": "Database reset successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
