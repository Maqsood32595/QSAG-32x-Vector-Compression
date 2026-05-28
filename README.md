# QSAG (Quantized Sparse-Aware Generation) Local Embedder

This repository contains an experimental, hyper-optimized local Retrieval-Augmented Generation (RAG) engine designed specifically for AI coding agents.

## What it does
QSAG takes standard 384-dimensional floating-point embeddings (generated locally via an ONNX MiniLM model) and uses a custom native Rust module (`squeezer`) to quantize them into 48-byte binary arrays. This achieves exactly a **32x compression ratio** (from 1,536 bytes down to 48 bytes). 

Retrieval is performed completely in-memory using brute-force, zero-deserialization POPCNT (Hamming distance) bitwise operations directly in Rust.

## How it helps in Local Coding
Modern Large Language Models (LLMs) suffer from the "Lost in the Middle" phenomenon. If you feed an AI a 100,000-token codebase, its attention mechanism will often ignore or hallucinate critical structural logic located in the middle of the prompt.

QSAG solves this by enforcing a strict RAG workflow for local agents:
1. **Surgical Precision:** Instead of passing the entire monolith to the LLM, QSAG instantly retrieves only the exact 3-4 relevant chunks of code.
2. **Tiny Footprint:** Standard local vector databases (like ChromaDB or FAISS) uncompress floats into RAM, turning a 100MB codebase into a 1GB+ memory hog. QSAG's 32x compression allows you to run vector retrieval in the background with virtually zero memory overhead.
3. **Speed:** By bypassing HNSW graph indices and relying purely on brute-force bitwise operations, codebase modifications can be instantly re-ingested and searched without computationally expensive graph re-balancing.

## Limitations & Real-World Constraints
* **Semantic Loss:** Quantizing 32-bit floats into 1-bit booleans introduces mathematical information loss. This tool is highly effective at finding specific codebase concepts (e.g., "Catmull-Rom Spline function"), but will perform worse than full-float cosine similarity on highly abstract or nuanced semantic queries.
* **Scale Ceiling:** The brute-force POPCNT approach is lightning fast for codebase-scale data (up to a few million chunks). Do not use this for web-scale search (e.g., searching Wikipedia). At global scale, you must use HNSW graphs.

> **Warning:** This architecture is highly experimental and currently in active development. Everything needs rigorous testing. It is not currently recommended for production enterprise environments without manual validation.
