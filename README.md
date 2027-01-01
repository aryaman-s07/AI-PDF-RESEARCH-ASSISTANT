
# AI PDF Research Assistant

An AI-powered PDF question-answering application built using Retrieval-Augmented Generation (RAG). Users can upload a PDF, ask questions about its contents, and receive answers grounded in relevant document passages.

## Features

- Upload and process PDF documents.
- Extract text while preserving page information.
- Split document text into overlapping chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve document embeddings using FAISS.
- Generate context-aware answers using Google Gemini.
- Display retrieved PDF sources with page and chunk information.
- Handle questions when relevant information is not found.
- Maintain conversation history during the active app session.

## Tech Stack

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- Google Gemini API
- NumPy

## Project Structure

pdf_chatbot/
│
├── app.py
├── read_pdf.py
├── chunker.py
├── embeddings.py
├── vector_store.py
├── rag.py
├── test_gemni.py
├── requirements.txt
├── .gitignore
└── README.md


## How It Works

1. The user uploads a PDF document.
2. Text is extracted from each page using PyPDF.
3. Extracted text is divided into chunks with overlap.
4. Sentence Transformers converts chunks into vector embeddings.
5. FAISS indexes the embeddings for similarity search.
6. A user's question is converted into an embedding.
7. FAISS retrieves relevant document chunks.
8. Retrieved context is passed to Google Gemini.
9. The application generates an answer and displays its PDF sources.

## Installation

### 1. Clone the repository


git clone https://github.com/aryaman-s07/AI-PDF-Research-Assistant.git
cd AI-PDF-RESEARCH-ASSISTANT


### 2. Create a virtual environment


python -m venv venv


Activate it on Windows:


venv\Scripts\activate


### 3. Install dependencies


pip install -r requirements.txt


### 4. Configure the Gemini API key

Create a '.env'  file in the project root and add your Google Gemini API key using the environment variable name expected by 'test_gemni.py'.

Never upload your '.env' file or expose your API key publicly.

### 5. Run the application


streamlit run app.py

Open the local Streamlit URL displayed in your terminal.

## Example Usage

1. Upload a PDF document.
2. Ask a question about its content.
3. View the generated answer.
4. Expand "View PDF sources" to inspect the retrieved passages.

## Current Limitations

- Answers depend on the quality of PDF text extraction and retrieval.
- Scanned PDFs may require OCR support.
- Retrieval settings may need adjustment for different documents.
- Conversation history is currently maintained in the active Streamlit session.

## Future Improvements

- Persistent conversation history using SQLite.
- Multiple PDF and document management.
- Improved retrieval using reranking.
- Better handling of scanned PDFs.
- Deployment and Docker integration.

## Author

Aryaman Sharma

GitHub: https://github.com/aryaman-s07
