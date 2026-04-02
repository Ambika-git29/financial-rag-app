# FastAPI Financial Document Management with Semantic Search

## Overview
This project is a FastAPI-based backend system that allows users to upload, manage, and semantically search financial documents using AI.

## Features
- User Authentication (JWT)
- Document Upload & Management
- Role-based structure (basic)
- Semantic Search using RAG
- FAISS vector database

## Tech Stack
- FastAPI
- SQLite
- FAISS
- Sentence Transformers
- PyPDF2

## How It Works
1. User uploads a financial document (PDF)
2. Text is extracted and split into chunks
3. Each chunk is converted into embeddings
4. Embeddings are stored in FAISS vector database
5. User query is converted into embedding
6. System retrieves most relevant chunks using similarity search

## APIs
- POST /auth/register
- POST /auth/login
- POST /documents/upload
- GET /documents
- POST /rag/index/{doc_id}
- POST /rag/search

## Example Query
financial risk due to debt

## Output
Returns most relevant document chunks based on semantic meaning