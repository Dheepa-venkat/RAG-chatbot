# RAG-Powered Website Chatbot

## Overview

The RAG-Powered Website Chatbot is an AI chatbot that can answer questions based only on the content of a given website.

The application recursively scrapes a website, cleans and chunks the content, generates embeddings, stores them in a vector database, retrieves the most relevant information, and uses Google's Gemini model to generate accurate answers.

This project demonstrates the implementation of a complete Retrieval-Augmented Generation (RAG) pipeline using Python.

---

## Features

* Scrapes any website recursively
* Cleans and processes website content
* Splits content into meaningful text chunks
* Generates vector embeddings
* Stores embeddings in a vector database
* Retrieves relevant information using semantic search
* Generates answers using Google Gemini
* Streamlit-based user interface
* FastAPI backend

---

## Tech Stack

### Backend

* Python
* FastAPI

### Frontend

* Streamlit

### AI & RAG

* Google Gemini API
* Vector Embeddings
* Retrieval-Augmented Generation (RAG)

### Other Libraries

* BeautifulSoup
* Requests
* FAISS (or your vector database)
* python-dotenv

---

## Project Structure

```
RAG-Website-Chatbot/
│
├── backend/
│   ├── app.py
│   ├── scraper.py
│   ├── cleaner.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── rag.py
│   ├── generator.py
│   └── requirements.txt
│
├── frontend/
│   └── streamlit_app.py
│
└── README.md
```

---

## How It Works

1. User enters a website URL.
2. The scraper extracts website content recursively.
3. Content is cleaned and split into chunks.
4. Embeddings are generated for each chunk.
5. Embeddings are stored in the vector database.
6. User asks a question.
7. The RAG pipeline retrieves the most relevant chunks.
8. Gemini generates an answer using only the retrieved context.

---

## Installation

Clone the repository

```
git clone https://github.com/Dheepa-venkat/RAG-chatbot.git
```

Move into the project

```
cd RAG-chatbot
```

Install dependencies

```
pip install -r backend/requirements.txt
```

Create a `.env` file inside the `backend` folder

```
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the backend

```
uvicorn backend.app:app --reload
```

Run the frontend

```
streamlit run frontend/streamlit_app.py
```

---

## Example Workflow

* Enter a website URL
* Wait for the website to be processed
* Ask questions related to that website
* Receive AI-generated answers based only on the website content
  
## Demo Video
* link should be uploaded

## Future Improvements

* Support PDF documents
* Support multiple websites simultaneously
* Chat history
* Source citations
* Authentication
* Docker deployment
* Cloud deployment
* Better UI/UX

---

