# QSAG Local Embedder (AST-Aware Grandchild Chunking Branch)

This branch (`version1_ast_chunking`) implements structural, AST-aware codebase chunking using `tree-sitter`. Instead of slicing files blindly into fixed character blocks, it parses files into Abstract Syntax Trees, extracts functions/methods/rules, and prepends active scope context to prevent semantic blur.

---

## Prerequisites
* **Python 3.13**
* **Rust compiler** (for building the native `squeezer` module)
* Python packages installed in virtual environment:
  * `tree-sitter`
  * `tree-sitter-javascript`
  * `tree-sitter-html`
  * `tree-sitter-css`

---

## Simple Guide: How to Use

### 1. Setup and Build
Compile the native Rust `squeezer` module and install python requirements:
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt   # or manual pip install maturin fastapi uvicorn tokenizers onnxruntime tree-sitter tree-sitter-javascript tree-sitter-html tree-sitter-css
maturin develop --release
python setup_onnx.py
```

### 2. Start the Local Server
Launch the FastAPI vector database and embedding server:
```powershell
.\venv\Scripts\python.exe embedder.py
```
The server will run on `http://127.0.0.1:8000`.

### 3. Ingest the Codebase
To clear the existing database, parse the codebase files structurally via `tree-sitter`, and index them:
```powershell
.\venv\Scripts\python.exe ingest_ast.py
```
*Note: This script will skip minified `.min.js` third-party vendor scripts and split lines longer than 1000 characters to prevent token truncation.*

### 4. Query the Database
To test the vector database retrieval performance:
```powershell
.\venv\Scripts\python.exe test_query.py
```

### 5. Compare with Flat Chunker
To compare the record count, database file sizes, and chunk lengths between the old flat chunker and this new AST chunker:
```powershell
.\venv\Scripts\python.exe compare_databases.py
```

---

## Limitations & Cautions (Same as Previous)

* **Information Loss from Quantization:** Compressing 32-bit floating-point vectors (1536 bytes) into 1-bit boolean vectors (48 bytes) introduces mathematical precision loss. It works well for matching concrete codebase symbols, functions, and keywords, but performs worse than unquantized float cosine similarity on highly abstract semantic queries.
* **Scale Limitations:** POPCNT (Hamming distance) search runs brute-force in-memory. This is highly suitable for codebase-scale data (up to a few million chunks), but will hit a performance ceiling at web scale.
* **Experimental Warning:** This architecture is experimental and currently in active development. It is not recommended for production environments without manual verification of the retrieved context.
