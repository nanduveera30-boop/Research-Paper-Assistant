---
name: rag-pipeline
description: Use when implementing or debugging Retrieval-Augmented Generation (RAG) features. Handles vector storage, embedding, and retrieval operations.
---

# RAG Pipeline Skill

This skill covers Retrieval-Augmented Generation implementation in the Research Paper Assistant.

## Core Components

- **Vector Store**: Manage document embeddings and similarity search
- **Embeddings**: Generate and store vector representations of documents
- **Retrieval**: Fetch relevant documents based on queries
- **Augmentation**: Combine retrieved context with generation

## When to Use

Use this skill when:
- Working with `utils/rag.py`
- Configuring the vector store in `vectorstore/`
- Implementing document retrieval
- Optimizing similarity search
- Debugging retrieval results
- Integrating new embedding models

## Key Concepts

- **Vector Embeddings**: Converting text to numerical vectors
- **Similarity Search**: Finding documents related to queries
- **Document Chunks**: Breaking large documents into searchable units
- **Context Window**: Managing retrieved context for generation

## Related Files

- `utils/rag.py` - RAG implementation
- `vectorstore/` - Vector storage directory
- `app.py` - Integration point

## Common Tasks

1. Initialize vector store
2. Add documents to embeddings
3. Query vector database
4. Tune retrieval parameters
5. Improve relevance scoring
