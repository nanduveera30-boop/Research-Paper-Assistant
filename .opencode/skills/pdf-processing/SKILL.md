---
name: pdf-processing
description: Use when working with PDF document parsing, extraction, and loading. Handles research paper PDF operations in the RAG pipeline.
---

# PDF Processing Skill

This skill assists with PDF document processing tasks within the Research Paper Assistant project.

## Key Operations

- **PDF Loading**: Parse and extract text from PDF documents
- **Document Parsing**: Extract structured content from research papers
- **Text Extraction**: Convert PDF pages to readable text format
- **Metadata Extraction**: Extract title, authors, abstract from papers

## When to Use

Use this skill when:
- Working with `utils/pdf_loader.py`
- Processing research paper PDFs
- Extracting text or metadata from documents
- Debugging document loading issues
- Improving PDF parsing quality

## Related Files

- `utils/pdf_loader.py` - Main PDF loading module
- `data/research paper.pdf` - Sample research paper
- `requirements.txt` - PDF processing dependencies

## Common Tasks

1. Load PDF and extract text
2. Parse document structure
3. Extract metadata (title, authors, abstract)
4. Handle multi-page documents
5. Process corrupted or unusual PDFs
