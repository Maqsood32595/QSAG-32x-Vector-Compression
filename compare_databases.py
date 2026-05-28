import os
import re

FLAT_DB_PATH = r"D:\Remote_dental_design\compressed_code_base\collab-version2.bin"
AST_DB_PATH = r"D:\Remote_dental_design\phase1\phase1_ast.bin"

def parse_database(db_path):
    if not os.path.exists(db_path):
        return None
        
    with open(db_path, "rb") as f:
        data = f.read()
        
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
            text = "<Binary/Unreadable>"
            
        records.append({
            "uuid": uuid_bytes.hex(),
            "text": text,
            "length": len(text)
        })
        
        offset = len_start + 4 + text_len
        
    return records

def print_stats(name, records, file_size):
    if not records:
        print(f"Database {name} has no records or could not be parsed.")
        return
        
    lengths = [r["length"] for r in records]
    avg_len = sum(lengths) / len(lengths)
    min_len = min(lengths)
    max_len = max(lengths)
    
    print(f"=== {name} ===")
    print(f"File Size: {file_size:,} bytes")
    print(f"Records Count: {len(records):,}")
    print(f"Average Chunk Size: {avg_len:.1f} characters")
    print(f"Min Chunk Size: {min_len:,} characters")
    print(f"Max Chunk Size: {max_len:,} characters")
    print()

def main():
    import sys
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass
        
    flat_records = parse_database(FLAT_DB_PATH)
    ast_records = parse_database(AST_DB_PATH)
    
    print("QSAG Vector DB Comparison Analysis")
    print("==================================\n")
    
    print_stats("Flat Chunked Database (collab-version2.bin)", flat_records, os.path.getsize(FLAT_DB_PATH))
    print_stats("AST-Aware Hierarchical Database (phase1_ast.bin)", ast_records, os.path.getsize(AST_DB_PATH))
    
    # Analyze files distribution in AST
    print("AST Database File & Scope Distribution:")
    print("---------------------------------------")
    file_chunks = {}
    context_types = {}
    
    for r in ast_records:
        text = r["text"]
        # Extract File header from text
        match_file = re.search(r'^// File: (.*?)$|^/\* File: (.*?)\s*\*/|^<!-- File: (.*?)\s*-->', text, re.MULTILINE)
        file_name = "Unknown"
        if match_file:
            file_name = match_file.group(1) or match_file.group(2) or match_file.group(3)
            file_name = file_name.strip()
            
        # Extract Context header
        match_context = re.search(r'^// Context: (.*?)$|^/\* File: .*? \| Context: (.*?)\s*\*/|^<!-- File: .*? \| Context: (.*?)\s*-->', text, re.MULTILINE)
        context = "Functional/Structural"
        if match_context:
            matched_val = next((g for g in match_context.groups() if g is not None), None)
            if matched_val:
                context = matched_val.strip()
            
        file_chunks[file_name] = file_chunks.get(file_name, 0) + 1
        context_types[context] = context_types.get(context, 0) + 1
        
    print(f"Total Unique Source/Virtual Files: {len(file_chunks)}")
    print("\nTop 10 Files by Chunk Count:")
    for f, count in sorted(file_chunks.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  - {f}: {count} chunks")
        
    print("\nContext Types Distribution:")
    for ctx, count in sorted(context_types.items(), key=lambda x: x[1], reverse=True):
        print(f"  - {ctx}: {count} chunks")
        
    print("\nSample Chunks Visual Comparison:")
    print("================================")
    
    print("\n[SAMPLE 1: Flat Chunk (Naive Slice)]")
    if flat_records:
        print(flat_records[5]["text"][:400] + "\n...")
        
    print("\n[SAMPLE 2: AST Chunk (Structural with Context)]")
    # Find a structural JS chunk
    js_chunk = None
    for r in ast_records:
        if r["text"].startswith("// File:") and "Context:" in r["text"] and "Global Module Scope" not in r["text"]:
            js_chunk = r["text"]
            break
    if js_chunk:
        print(js_chunk[:400] + "\n...")
    else:
        print("None found")

if __name__ == "__main__":
    main()
