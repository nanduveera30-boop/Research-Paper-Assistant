# Spec: Core RAG Pipeline

## Overview
Retrieval-Augmented Generation pipeline for research paper question answering.

## Requirements
- PDF document ingestion and text chunking
- FAISS vector store for semantic search
- Ollama-based embeddings and LLM inference
- Support for multiple document formats

## Architecture
1. PDF to Text Extraction to Chunking to Embeddings to FAISS Index
2. Query to Embedding to Similarity Search to Context to LLM to Answer

## API
- `utils/pdf_loader.py`: PDF parsing and text splitting
- `utils/rag.py`: Vector store creation and query answering

## Testing Strategy
- Unit tests for text splitting
- Integration tests for vector store operations
- End-to-end tests for query answering
