# Research-Paper-Assistant Agent

This repository is an AI assistant project designed to ingest research papers, build a retriever index, and answer user questions through a Streamlit interface.

## Purpose

- Provide a stable Retrieval Augmented Generation (RAG) chatbot for PDF-based research documents.
- Enable fast document ingestion, indexing, and question-answering.
- Generate concise summaries of research papers.
- Maintain compatibility with the installed LangChain and model integration stack.

## Scope

- Input: PDF documents and multimedia content uploaded by the user.
- Output: chat-based answers, summaries, and previews of extracted content.
- Environment: Streamlit app running locally with session state and cached vectorstore support.

## Core Capabilities

- Load and parse research PDFs via `utils/pdf_loader.py`.
- Split text into chunks for embedding and retrieval using LangChain-compatible splitters.
- Build a FAISS-backed vectorstore in `vectorstore/`.
- Answer user queries with retrieval-augmented generation using `utils/rag.py`.
- Produce lightweight document summaries through `utils/summarizer.py`.
- Present an interactive upload and chat experience in `app.py`.

## Project Structure

- `app.py` — Streamlit application entrypoint and UI orchestration.
- `utils/pdf_loader.py` — PDF loader and text splitting utilities.
- `utils/rag.py` — Vectorstore creation, retrieval, and QA functions.
- `utils/summarizer.py` — Summary generation helper.
- `utils/prompts.py` — Prompt templates for QA and summarization.
- `requirements.txt` — Python package dependencies.
- `vectorstore/` — Local storage for FAISS index files.
- `data/` — Optional workspace for uploaded or processed data artifacts.

## Notes for Agents

- Use markdown headings and bullets to document behavior clearly.
- Avoid pretending to execute code unless a runtime check is available.
- Favor stable, minimal functionality over experimental shortcuts.
- If the user asks for changes, validate that the modified file remains well-formed markdown.

## Example Usage

- Start the Streamlit app with `streamlit run app.py`.
- Upload research PDFs in the app UI.
- Generate summaries and ask questions in the chat interface.
- Review the vectorstore and utility modules when debugging import or runtime issues.
