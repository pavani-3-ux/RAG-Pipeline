# RAG-Pipeline
# RAG Pipeline Project

## 📌 Overview
This project implements an end-to-end Retrieval-Augmented Generation (RAG) pipeline that enables Large Language Models (LLMs) to answer questions based on custom documents. The system extracts, cleans, chunks, embeds, stores, retrieves, and generates context-aware responses.

## 🚀 Features
- Document Extraction
- Text Cleaning & Preprocessing
- Text Chunking
- Embedding Generation
- Vector Database Storage
- Semantic Search
- Context Retrieval
- LLM-Based Answer Generation
- Question Answering on Custom Data

## 🛠️ Tech Stack
- Python
- LangChain
- Ollama
- ChromaDB / FAISS
- Sentence Transformers
- Pandas
- NumPy

## 📂 Project Workflow

### 1. Data Extraction
Extract text from source documents (PDF, TXT, etc.).

### 2. Data Cleaning
Remove unwanted spaces, special characters, and formatting issues.

### 3. Text Chunking
Split large documents into smaller meaningful chunks.

### 4. Embedding Creation
Convert text chunks into vector embeddings.

### 5. Vector Storage
Store embeddings in a vector database.

### 6. User Query
Accept questions from users.

### 7. Similarity Search
Retrieve the most relevant chunks.

### 8. Context Building
Combine retrieved chunks into context.

### 9. Answer Generation
Send context and question to the LLM for response generation.

## 🔄 Pipeline Architecture

Document
↓
Extraction
↓
Cleaning
↓
Chunking
↓
Embeddings
↓
Vector Database
↓
User Query
↓
Similarity Search
↓
Context Retrieval
↓
LLM
↓
Answer

## ▶️ How to Run

1. Clone the repository
```bash
git clone <repository-url>
