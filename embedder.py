import os
import sys
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import time
import math
import re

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

class BM25Index:
    def __init__(self, corpus: list[dict], k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.corpus = corpus  # List of {"id": uuid, "text": text}
        self.corpus_size = len(corpus)
        
        # Tokenize all documents
        self.doc_lens = []
        self.doc_freqs = []
        self.df = {}
        self.idf = {}
        
        total_len = 0
        for doc in corpus:
            tokens = self.tokenize(doc["text"])
            self.doc_lens.append(len(tokens))
            total_len += len(tokens)
            
            freqs = {}
            for t in tokens:
                freqs[t] = freqs.get(t, 0) + 1
            self.doc_freqs.append(freqs)
            
            for t in freqs:
                self.df[t] = self.df.get(t, 0) + 1
                
        self.avg_doc_len = (total_len / self.corpus_size) if self.corpus_size > 0 else 0
        
        # Compute IDF
        for term, freq in self.df.items():
            self.idf[term] = math.log((self.corpus_size - freq + 0.5) / (freq + 0.5) + 1.0)
            
    def tokenize(self, text: str) -> list[str]:
        # Simple alphanumeric tokenizer for source code
        return re.findall(r'[a-zA-Z0-9_]+', text.lower())
        
    def get_scores(self, query: str) -> dict[str, float]:
        query_tokens = self.tokenize(query)
        scores = {}
        
        for token in query_tokens:
            if token not in self.idf:
                continue
            idf = self.idf[token]
            for i, doc in enumerate(self.corpus):
                freq = self.doc_freqs[i].get(token, 0)
                if freq == 0:
                    continue
                doc_len = self.doc_lens[i]
                numerator = freq * (self.k1 + 1)
                denominator = freq + self.k1 * (1 - self.b + self.b * doc_len / self.avg_doc_len)
                scores[doc["id"]] = scores.get(doc["id"], 0.0) + idf * (numerator / denominator)
                
        return scores

def load_all_records() -> list[dict]:
    if not os.path.exists(DATABASE_PATH):
        return []
        
    with open(DATABASE_PATH, "rb") as db_file:
        data = db_file.read()
        
    records = []
    offset = 0
    packed_size = 48
    record_header_size = 16 + packed_size + 4
    
    while offset + record_header_size <= len(data):
        uuid_bytes = data[offset:offset+16]
        len_start = offset + 16 + packed_size
        text_len = int.from_bytes(data[len_start:len_start+4], byteorder='little')
        
        text_bytes = data[len_start+4 : len_start+4+text_len]
        try:
            text = text_bytes.decode('utf-8')
        except:
            text = ""
            
        uuid_str = uuid_bytes.hex()
        records.append({
            "id": uuid_str,
            "text": text
        })
        
        offset = len_start + 4 + text_len
        
    return records

bm25_index = None

def get_bm25_index() -> BM25Index:
    global bm25_index
    if bm25_index is None:
        records = load_all_records()
        bm25_index = BM25Index(records)
    return bm25_index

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
            
        # Reset cached BM25 index
        global bm25_index
        bm25_index = None
            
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
        
        # 1. Get embedding and quantize it
        query_vector = compute_embedding(request.query)
        query_packed = squeezer.quantize(query_vector)
        
        # 2. Get BM25 scores for all docs in database
        bm25 = get_bm25_index()
        bm25_scores = bm25.get_scores(request.query)
        
        # 3. Read full database file to run POPCNT
        with open(DATABASE_PATH, "rb") as db_file:
            db_bytes = db_file.read()
            
        total_records = len(bm25.corpus)
        if total_records == 0:
            return {"results": [], "query_duration_us": 0}
            
        # We query Rust squeezer for ALL records to get exact Hamming distances
        raw_results = squeezer.search_database(query_packed, db_bytes, total_records)
        
        # 4. Normalize and merge scores
        max_bm25 = max(bm25_scores.values()) if bm25_scores else 0.0
        
        hybrid_results = []
        for uuid_str, distance, text in raw_results:
            vector_sim = 1.0 - (distance / 384.0)
            
            raw_bm25 = bm25_scores.get(uuid_str, 0.0)
            bm25_sim = (raw_bm25 / max_bm25) if max_bm25 > 0.0 else 0.0
            
            # Combined score: 50% Vector, 50% BM25
            combined_score = 0.5 * vector_sim + 0.5 * bm25_sim
            
            hybrid_results.append({
                "id": uuid_str,
                "hamming_distance": distance,
                "vector_similarity": round(vector_sim * 100, 2),
                "bm25_score": round(raw_bm25, 4),
                "bm25_similarity": round(bm25_sim * 100, 2),
                "bit_density": round(combined_score * 100, 2),
                "text": text
            })
            
        # Sort candidates by combined score descending
        hybrid_results.sort(key=lambda x: x["bit_density"], reverse=True)
        results = hybrid_results[:request.top_k]
        
        duration_us = (time.perf_counter_ns() - t0) / 1000.0
        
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
        global bm25_index
        bm25_index = None
        return {"status": "success", "message": "Database reset successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
