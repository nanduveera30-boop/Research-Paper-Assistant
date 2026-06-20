# Research Paper Assistant — User Manual

## Overview

Research Paper Assistant is a Streamlit-based application for interacting with research papers using AI. It supports document upload, summarization, RAG-based Q&A, and multimedia processing.

## Getting Started

### Installation

1. Clone the repository:
   ```bash
   git clone https://code.swecha.org/Alakananda/research-paper-assistant.git
   cd research-paper-assistant
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Install Ollama and pull required models:
   ```bash
   ollama pull llama3
   ollama pull nomic-embed-text
   ```

5. Run the application:
   ```bash
   streamlit run app.py
   ```

## Features

### Upload + Summary Tab

1. Upload PDF, text, or multimedia files
2. Click "Index uploaded content" to process files
3. Click "Generate summary" to get an AI-generated summary

### RAG Chat Tab

1. Select QA Mode: "RAG (FAISS)" or "PyMuPDF4LLM"
2. Type your question about the uploaded content
3. View the AI-generated answer with source snippets

## Example Questions

- What is this paper about?
- Summarize this research paper
- What are the main contributions?
- What methodology is used?
- What are the experimental results?

## Troubleshooting

- **Streamlit not found**: Ensure your virtual environment is activated
- **Ollama errors**: Make sure Ollama is running and models are pulled
- **Indexing fails**: Check file format is supported (PDF, TXT, images, audio, video)

## Support

For issues and feature requests, please open an issue on the repository.
