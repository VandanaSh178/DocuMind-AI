# DocuMind AI – Intelligent Document Assistant

DocuMind AI is an AI-powered document question-answering application built using Retrieval-Augmented Generation (RAG).

Users can upload PDF documents and ask questions about their contents. The application retrieves relevant information, reranks the results, and generates context-aware answers with source citations.

## Features

- PDF document upload and text extraction
- Text chunking with overlapping sections
- Semantic embeddings using Sentence Transformers
- Cloud vector storage using Qdrant
- Similarity-based document retrieval
- Context reranking using Cohere
- Grounded answer generation using Groq
- Source citations with document names and page numbers
- Graceful handling of questions not covered by documents
- Document listing and deletion
- Token usage and response-time tracking

## Tech Stack

### Frontend
- React.js
- Vite
- Axios
- Lucide React
- CSS

### Backend
- Python
- FastAPI
- Sentence Transformers
- PyPDF
- Qdrant Cloud
- Cohere Rerank
- Groq API

## Architecture

1. User uploads a PDF through the React frontend.
2. FastAPI extracts text from the document.
3. Extracted text is divided into overlapping chunks.
4. Sentence Transformers generates vector embeddings.
5. Embeddings and document metadata are stored in Qdrant Cloud.
6. User submits a question.
7. The question is converted into an embedding and relevant chunks are retrieved.
8. Cohere reranks the retrieved chunks.
9. Groq generates an answer using the selected document context.
10. The frontend displays the answer with source citations and usage information.

## Project Structure

```text
DocuMind-AI/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── config.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── .gitignore
└── README.md
```

## Environment Variables

Create a `.env` file inside the backend directory.

```env
APP_NAME=DocuMind AI
FRONTEND_URL=http://localhost:5173

QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key

GROQ_API_KEY=your_groq_api_key
COHERE_API_KEY=your_cohere_api_key

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
COLLECTION_NAME=documind_documents
```

Never commit your actual API keys.

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/VandanaSh178/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the backend `.env` file with your API credentials.

Start FastAPI:

```bash
uvicorn app.main:app --reload --port 8000
```

API documentation:

`http://localhost:8000/docs`

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

## Future Improvements

- Support for multiple document formats
- Conversation history
- Improved document management
- Advanced retrieval strategies
- Production deployment and monitoring