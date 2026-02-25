# Domain-Specific RAG Chatbot

## Overview
This project implements a Retrieval-Augmented Generation (RAG) based chatbot
that answers user queries strictly from uploaded domain-specific documents.

## Architecture
User Query → Embedding → FAISS Retrieval → LLM → Grounded Answer

## Tech Stack
- Streamlit
- FAISS
- Sentence Transformers
- OpenAI API

## Setup

1. Clone repository
2. Add OPENAI_API_KEY to .env
3. Install dependencies:
   pip install -r requirements.txt
4. Run:
   streamlit run app.py

## Design Decisions
- Recursive chunking for better semantic grouping
- FAISS for fast similarity search
- Temperature = 0 to reduce hallucinations
- Strict grounding prompt

## Future Improvements
- Hybrid search (BM25 + vector)
- Reranking model
- Document citations
- Cloud deployment.
