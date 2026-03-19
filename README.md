# 🚀 Autonomous B2B Intelligence Agent (RAG Pipeline)

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688?style=for-the-badge&logo=fastapi)
![LangChain](https://img.shields.io/badge/LangChain-Integration-green?style=for-the-badge)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-blueviolet?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.1-orange?style=for-the-badge)

A production-grade, asynchronous Retrieval-Augmented Generation (RAG) backend API. Built to ingest complex, unstructured B2B documents (like legal contracts or financial reports) and provide strictly grounded, hallucination-free AI analysis.

Designed for high concurrency and ultra-low latency inference.

## 🧠 System Architecture

This pipeline is built on a modern AI/Backend stack prioritizing speed and modularity:

* **The Engine:** `FastAPI` handles asynchronous routing, allowing the server to process multiple heavy AI requests simultaneously without blocking.
* **The Memory (Vector DB):** `Pinecone` stores dense vector embeddings. 
* **The Translator:** `HuggingFace (all-MiniLM-L6-v2)` generates 384-dimensional embeddings locally, capturing the deep semantic meaning of text chunks.
* **The Brain (LLM):** `LLaMA-3.1-8b-instant` via the `Groq` API for blazing-fast inference speeds.
* **The Orchestrator:** `LangChain` stitches the document loaders, vector stores, and prompt templates together.

## 🔌 Core API Endpoints

Interactive Swagger UI documentation is auto-generated and available at `/docs`.

### 1. `POST /ingest`
**Purpose:** Prepares and memorizes a document.
* **Action:** Reads a target PDF (`sample.pdf`), utilizes a `RecursiveCharacterTextSplitter` to chunk the text (1000 chars, 200 overlap to maintain context), translates chunks into vector embeddings, and upserts them into Pinecone.
* **Response:**
  ```json
  {
    "status": "success",
    "message": "Stored 15 pieces in Pinecone!"
  }
