# DocuMind AI – Intelligent Document Assistant

An AI-powered document assistant that allows users to upload PDF documents and ask questions in natural language. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information, rerank results, and generate context-grounded answers with source citations.

🌐 **Live Demo:** https://documind-ai-snowy.vercel.app

⚙️ **Backend API:** https://documind-ai-v4nt.onrender.com

📖 **API Documentation:** https://documind-ai-v4nt.onrender.com/docs

---

## 🚀 Features

- **PDF Upload:** Upload PDF documents through an interactive web interface.
- **Text Extraction:** Extract text from PDF documents using PyPDF.
- **Intelligent Chunking:** Split extracted text into smaller overlapping chunks while preserving page metadata.
- **Vector Embeddings:** Generate 384-dimensional embeddings using FastEmbed.
- **Cloud Vector Database:** Store and search document embeddings using Qdrant Cloud.
- **Semantic Search:** Retrieve relevant document chunks based on user questions.
- **AI Reranking:** Improve retrieval relevance using Cohere Rerank.
- **Grounded AI Answers:** Generate context-aware answers using Groq LLM.
- **Source Citations:** Display document names and page references with generated answers.
- **Graceful No-Answer Handling:** Avoid generating unsupported answers when relevant information is unavailable.
- **Document Management:** View uploaded documents and delete them when needed.
- **Usage Metrics:** Display response time and token consumption.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, Vite, Axios, Lucide React |
| Backend | Python, FastAPI |
| PDF Processing | PyPDF |
| Text Embeddings | FastEmbed |
| Embedding Model | BAAI/bge-small-en-v1.5 |
| Vector Database | Qdrant Cloud |
| Reranking | Cohere Rerank v3.5 |
| LLM | Groq API – openai/gpt-oss-120b |
| Deployment | Vercel, Render |

---

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Ingestion Pipeline

1. User uploads a PDF through the React frontend.
2. FastAPI receives the document.
3. PyPDF extracts text and page information.
4. The extracted text is divided into overlapping chunks.
5. FastEmbed generates vector embeddings for each chunk.
6. Qdrant Cloud stores the embeddings along with document metadata.

### Question Answering Pipeline

1. User submits a natural language question.
2. FastEmbed converts the question into a vector embedding.
3. Qdrant retrieves the top 10 semantically similar document chunks.
4. Cohere Rerank evaluates and selects the most relevant chunks.
5. Relevant context is passed to the Groq LLM.
6. The LLM generates an answer grounded in the retrieved context.
7. The frontend displays the answer, source citations, response time, and token usage.

### Architecture Flow

```text
             USER
               |
               v
        React Frontend
               |
               v
          FastAPI
               |
       PDF Upload / Chat
               |
        +------+------+
        |             |
        v             v
   PDF Processing   Question
        |             |
        v             v
   Text Chunking   FastEmbed
        |             |
        v             v
     FastEmbed     Qdrant Search
        |             |
        v             v
   Qdrant Cloud    Top 10 Chunks
                      |
                      v
                Cohere Rerank
                      |
                      v
                Top 5 Chunks
                      |
                      v
                  Groq LLM
                      |
                      v
              Grounded Answer
                      |
                      v
              Source Citations
                      |
                      v
               React Frontend
```

---

## 📂 Project Structure

```text
DocuMind-AI/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── documents.py
│   │   │   └── chat.py
│   │   │
│   │   ├── services/
│   │   │   ├── pdf_processor.py
│   │   │   ├── text_chunker.py
│   │   │   ├── embedding_service.py
│   │   │   ├── vector_store.py
│   │   │   ├── retrieval_service.py
│   │   │   ├── reranker_service.py
│   │   │   └── llm_service.py
│   │   │
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── create_collection.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── index.html
│   ├── package.json
│   └── .env.example
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11+
- Node.js and npm
- Git
- Qdrant Cloud account
- Groq API key
- Cohere API key

### 1. Clone the Repository

```bash
git clone https://github.com/VandanaSh178/DocuMind-AI.git

cd DocuMind-AI
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

Use the following configuration:

```env
APP_NAME=DocuMind AI
FRONTEND_URL=http://localhost:5173

QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key

GROQ_API_KEY=your_groq_api_key
COHERE_API_KEY=your_cohere_api_key

EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
COLLECTION_NAME=documind_documents
```

Never commit your actual `.env` file or expose API keys publicly.

### 4. Initialize Qdrant Collection

Run:

```bash
python create_collection.py
```

This initializes the Qdrant collection with the required vector configuration.

### 5. Start the Backend

```bash
uvicorn app.main:app --reload --port 8000
```

Backend URL:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### 6. Frontend Setup

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend URL:

http://localhost:5173

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome endpoint |
| GET | `/health` | Health check |
| POST | `/api/documents/upload` | Upload and process a PDF |
| GET | `/api/documents/` | Retrieve uploaded documents |
| DELETE | `/api/documents/{filename}` | Delete a document |
| POST | `/api/chat/ask` | Ask questions about documents |

Interactive API documentation is available at `/docs`.

---

## 🧠 RAG Configuration

DocuMind AI uses a Retrieval-Augmented Generation (RAG) pipeline to retrieve relevant document information and generate grounded answers.

### Document Chunking

- **Chunk Size:** 1,000 characters
- **Chunk Overlap:** 200 characters
- **Page Metadata:** Preserved with each chunk.
- **Source Metadata:** Original PDF filename is stored with each chunk.

Overlapping chunks help preserve context across document boundaries.

### Embedding and Vector Storage

| Component | Configuration |
|---|---|
| Embedding Model | BAAI/bge-small-en-v1.5 |
| Embedding Provider | FastEmbed |
| Embedding Dimensions | 384 |
| Vector Database | Qdrant Cloud |
| Collection Name | documind_documents |
| Similarity Metric | Cosine Similarity |

### Retrieval and Reranking

1. Convert the user's question into a vector embedding.
2. Retrieve the top 10 semantically similar chunks from Qdrant.
3. Use Cohere Rerank v3.5 to evaluate their relevance.
4. Select the top 5 reranked chunks.
5. Filter out chunks with a reranking score below 0.15.
6. Pass the relevant context to the Groq LLM.

### Answer Generation

The Groq-hosted `openai/gpt-oss-120b` model generates answers using the retrieved document context.

- Answers are restricted to the provided document context.
- Inline source citations identify the supporting document and page.
- Source cards display the PDF filename, page number, and retrieved text snippet.
- Unsupported questions receive a graceful no-answer response.

This pipeline helps improve answer relevance, traceability, and grounding in uploaded documents.

### Qdrant Collection and Upsert Strategy

DocuMind AI stores document embeddings in a Qdrant Cloud collection.

**Collection Configuration**

| Property | Value |
|---|---|
| Collection Name | `documind_documents` |
| Vector Size | 384 |
| Distance Metric | Cosine |
| Payload Index | `source` |
| Payload Index Type | Keyword |

**Stored Point Structure**

Each document chunk is stored as a Qdrant point containing:

- UUID-based point ID.
- 384-dimensional embedding vector.
- Chunk ID.
- Original chunk text.
- Source PDF filename.
- Page number.
- Character count.

**Upsert Strategy**

1. Extract and split the uploaded PDF into chunks.
2. Generate an embedding for each chunk.
3. Create a Qdrant point for each chunk with a UUID.
4. Store the embedding and metadata using Qdrant's `upsert()` operation.
5. Retrieve document information using Qdrant scroll operations.
6. Delete all points belonging to a document using a filter on its source filename.

The `source` keyword payload index supports efficient document-specific filtering during deletion.

The application checks whether the collection exists before creating it, allowing existing collections to be reused.

## ☁️ Deployment

The application is deployed using separate frontend and backend services.

| Component | Platform |
|---|---|
| React Frontend | Vercel |
| FastAPI Backend | Render |
| Vector Database | Qdrant Cloud |
| LLM Inference | Groq |
| Reranking | Cohere |

### Production Environment Variables

**Render Backend:**

Configure the backend environment variables in the Render dashboard.

Set:

```env
FRONTEND_URL=https://documind-ai-snowy.vercel.app
```

Add the required Qdrant, Groq, and Cohere credentials securely.

**Vercel Frontend:**

Set:

```env
VITE_API_URL=https://documind-ai-v4nt.onrender.com
```

---

## 🧪 Evaluation and Testing

DocuMind AI was tested using a sample PDF containing project descriptions, programming languages, and candidate information.

### Evaluation Dataset

Five questions were manually tested to evaluate retrieval relevance, answer correctness, source attribution, and no-answer handling.

| # | Question | Expected Behavior | Result |
|---|---|---|---|
| 1 | What projects are mentioned in the resume? | Identify all listed projects | Pass |
| 2 | Which programming languages are listed? | Return the listed languages | Pass |
| 3 | What internship experience is mentioned? | Identify whether internship experience is present | Pass |
| 4 | Which technologies were used in ANPR? | Identify the technologies used in the project | Pass |
| 5 | Is the candidate's office lunch menu mentioned? | Return a graceful no-answer response | Pass |

### Evaluation Summary

| Metric | Result |
|---|---:|
| Total Questions | 5 |
| Correct Answers | 5 |
| Failed Answers | 0 |
| Preliminary Success Rate | 100% |

**Evaluation Method:** Manual comparison of generated answers against the sample PDF.

All five test questions produced expected results, including the unsupported-information test.

**Note:** This is a preliminary evaluation using a small manually curated dataset. The success rate should not be interpreted as a comprehensive measure of retrieval precision, recall, or overall system accuracy.

Detailed test cases and results are available in [`docs/evaluation.md`](docs/evaluation.md).

## 🔒 Security Considerations

- API credentials are stored in backend environment variables.
- Frontend environment variables contain only the public backend URL.
- CORS is configured to allow the frontend origin.
- The LLM is instructed to answer using retrieved document context.
- Uploaded documents should not contain sensitive personal information when used in public demonstrations.

---

## 🔮 Future Improvements

- Support for DOCX and TXT document formats.
- Multi-document conversational memory.
- Advanced hybrid search combining keyword and semantic retrieval.
- More comprehensive evaluation metrics.
- Streaming AI responses.
- Improved document preview and page navigation.
- Authentication and user-specific document management.

---

## ⚠️ Current Limitations

- **PDF-only Support:** Currently supports PDF uploads; DOCX and TXT formats are not implemented.
- **No Conversational Memory:** Each question is processed independently without maintaining previous chat context.
- **Semantic Retrieval:** Uses vector similarity search without hybrid keyword-based retrieval.
- **Single Evaluation Dataset:** Current evaluation uses five manually curated questions and is not a comprehensive benchmark.
- **No User Authentication:** Document management is not separated by individual user accounts.
- **No Text Paste Input:** Documents must currently be uploaded as PDF files.

These limitations represent areas for future development.

## 👩‍💻 Author

**Vandana Sharma**

B.Tech – Electronics and Communication Engineering  
National Institute of Technology Manipur

GitHub: https://github.com/VandanaSh178

---

⭐ If you find this project interesting, consider giving the repository a star!