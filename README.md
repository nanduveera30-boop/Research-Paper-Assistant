# 📄 Research Paper Assistant

## Overview

Research Paper Assistant is a Streamlit-based application that helps users interact with research papers and documents using Artificial Intelligence.

The project supports both traditional Retrieval-Augmented Generation (RAG) and a lightweight local-first document question-answering workflow using PyMuPDF4LLM and Ollama.

Users can upload research papers, generate summaries, and ask questions directly from document content.

---

## Features

### 🔍 RAG-Based Question Answering

* PDF document ingestion
* Text chunking and indexing
* FAISS vector database
* Semantic retrieval using embeddings
* Llama 3 powered question answering

### 📄 Local-First Document QA

* PyMuPDF4LLM document extraction
* Markdown-based document processing
* Local Llama 3 inference using Ollama
* No external APIs required

### 📝 Research Paper Summarization

* Automatic document summarization
* Quick overview of uploaded papers

### 🎥 Multimedia Support

* Image uploads
* Audio uploads
* Video uploads
* Multimedia preview support

### 💻 User Interface

* Streamlit-based interactive interface
* Upload and Summary tab
* RAG Chat tab
* Multiple QA modes

---

## System Architecture

### RAG Workflow

```text
PDF
↓
Text Chunking
↓
Embeddings (nomic-embed-text)
↓
FAISS Vector Store
↓
Similarity Search
↓
Llama3 (Ollama)
↓
Answer
```

### Local-First Workflow

```text
PDF
↓
PyMuPDF4LLM
↓
Markdown Extraction
↓
Llama3 (Ollama)
↓
Answer
```

---

## Technologies Used

* Python 3.11
* Streamlit
* LangChain
* FAISS
* Ollama
* Llama 3
* PyMuPDF4LLM
* PyMuPDF
* Pandas
* NumPy

---

## Installation

### Clone Repository

```bash
git clone https://code.swecha.org/Alakananda/research-paper-assistant.git
cd research-paper-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama.

Pull the required models:

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

---

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## Usage

### Upload Documents

1. Open the Upload + Summary tab.
2. Upload a PDF document.
3. Click **Index Uploaded Content**.

### Generate Summary

1. Upload and index a document.
2. Click **Generate Summary**.

### Ask Questions Using RAG

1. Open the RAG Chat tab.
2. Select **RAG (FAISS)**.
3. Ask questions about the uploaded paper.

### Ask Questions Using PyMuPDF4LLM

1. Open the RAG Chat tab.
2. Select **PyMuPDF4LLM**.
3. Ask questions directly from the extracted document content.

---

## Example Questions

* What is this paper about?
* Summarize this research paper.
* What are the main contributions?
* What methodology is used?
* What are the experimental results?

---

## Project Structure

```text
Research-Paper-Assistant/
│
├── app.py
├── lightweight_qa.py
├── requirements.txt
├── README.md
│
├── data/
│
├── utils/
│   ├── multimedia.py
│   ├── pdf_loader.py
│   ├── prompts.py
│   ├── rag.py
│   └── summarizer.py
│
└── vectorstore/
```

---

## Future Enhancements

* Multi-document question answering
* Citation generation
* Research paper comparison
* Multilingual support
* Local Llama.cpp integration
* Advanced document search

---

## Author

**Alakananda**

AI and Research Paper Assistant Project

---

## License

This project is developed for educational and research purposes.
