# Spec: RAG Pipeline

## Overview
Retrieval-Augmented Generation pipeline for research paper question answering.

## Requirements
- PDF document ingestion and text chunking
- FAISS vector store for semantic search
- Ollama-based embeddings and LLM inference
- Support for multiple document formats

## Architecture
1. PDF → Text Extraction → Chunking → Embeddings → FAISS Index
2. Query → Embedding → Similarity Search → Context → LLM → Answer

## Implementation
- `utils/pdf_loader.py`: PDF parsing and text splitting
- `utils/rag.py`: Vector store creation and query answering
- Uses `nomic-embed-text` for embeddings and `llama3` for generation

## Testing
- Unit tests for text splitting
- Integration tests for vector store operations
- End-to-end tests for query answering
