# Spec: Document Summarization

## Overview
AI-powered summarization of research papers and documents.

## Requirements
- Generate concise summaries of uploaded documents
- Support for long documents via chunking
- Configurable summary length and style

## Architecture
1. Document Text to Prompt Template to LLM to Summary

## API
- `utils/summarizer.py`: Summary generation using Ollama
- `utils/prompts.py`: Prompt templates for summarization

## Testing Strategy
- Unit tests for prompt formatting
- Integration tests with mock LLM responses
