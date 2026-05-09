# Local RAG Pipeline

Chat with your PDFs locally using Gemma + LangChain + FastAPI

## Stack
- Gemma3 (via Ollama) — local LLM
- ChromaDB — vector store
- LangChain — RAG pipeline
- FastAPI — API server

## Setup
1. Install Ollama and pull Gemma
```bash
   ollama pull gemma3
```
2. Install dependencies
```bash
   pip install -r requirements.txt
```
3. Run
```bash
   uvicorn main:app --reload
```
4. Open http://localhost:8000/docs

## Usage
- POST /upload → upload a PDF
- POST /ask    → ask a question

## Demo

![Swagger UI](/Rag_project/image.png)