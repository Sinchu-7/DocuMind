# 📚 DocuMind – AI-Powered Document Intelligence & RAG Chat

DocuMind is an AI-powered document intelligence application built using **Retrieval-Augmented Generation (RAG)**. It allows users to upload PDF documents, extract and process their content, generate vector embeddings, and interact with their documents through natural-language conversations.

By combining semantic search with document-grounded question answering, DocuMind helps users retrieve relevant information quickly and receive contextual answers with source citations.

---

## ✨ Key Features

- **User Authentication** – User registration and login with JWT-based authentication.
- **PDF Document Upload** – Secure PDF validation and server-side file storage.
- **Document Ingestion** – Upload and process PDF documents through an interactive interface.
- **Text Extraction** – Extracts page-level text using PyMuPDF.
- **Text Preprocessing** – Cleans extracted content and normalizes whitespace.
- **Intelligent Chunking** – Splits documents into overlapping text chunks for better retrieval.
- **Semantic Embeddings** – Generates vector embeddings using Sentence Transformers (`all-MiniLM-L6-v2`).
- **Vector Database** – Stores and retrieves document embeddings using persistent ChromaDB.
- **RAG Pipeline** – Retrieves relevant document chunks and constructs context-aware prompts.
- **AI-Powered Chat** – Enables natural-language conversations with uploaded documents.
- **Source Citations** – Provides references to relevant document pages and retrieved content.
- **Streaming Responses** – Displays generated answers progressively through the React chat interface.
- **Unit Testing** – Includes tests for document ingestion and chat API endpoints.
- **Continuous Integration** – GitHub Actions automatically executes tests on code pushes.
- **Docker Support** – Containerized development and deployment configuration.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML, CSS |
| Backend | Python, FastAPI |
| Authentication | JWT |
| PDF Processing | PyMuPDF |
| Text Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Testing | Pytest |
| CI/CD | GitHub Actions |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |

---

## 🏗️ System Architecture

```text
             USER
               |
               v
        React Frontend
               |
               v
         FastAPI Backend
               |
       +-------+-------+
       |               |
       v               v
  Authentication   PDF Upload
                       |
                       v
                Text Extraction
                   (PyMuPDF)
                       |
                       v
                Text Cleaning
                       |
                       v
                 Text Chunking
                       |
                       v
              Embedding Generation
               (Sentence Transformers)
                       |
                       v
                  ChromaDB
               (Vector Storage)
                       |
                       v
             Semantic Retrieval
                       |
                       v
               RAG Pipeline
                       |
                       v
               LLM Integration
                       |
                       v
             Answer + Citations
                       |
                       v
                React Chat UI
```

---

## 📂 Project Structure

```text
DocuMindRepo/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── auth/
│   ├── documents/
│   ├── chat/
│   ├── embeddings/
│   └── vector_store/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│   ├── package.json
│   └── index.html
│
├── tests/
│   ├── test_chat.py
│   └── test_ingest.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── chroma_db/
├── uploads/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
└── README.md
```

*Note: The structure above represents the intended organization; actual filenames may vary depending on the current implementation.*

---

## 🚀 Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.11 or higher
- Node.js 20 or higher
- npm
- Git
- Docker (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/Sinchu-7/DocuMind.git
cd DocuMindRepo
```

### 2. Backend Setup

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Start the FastAPI development server:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

`http://localhost:8000`

API documentation:

`http://localhost:8000/docs`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

`http://localhost:5173`

---

## 🔐 Environment Configuration

Create a `.env` file in the repository root using `.env.example` as a reference.

```env
JWT_SECRET=your_secure_jwt_secret
CHROMA_DB_PATH=./chroma_db
```

**Important:** Never commit your actual `.env` file or expose secret keys in your GitHub repository.

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate and receive a JWT |
| POST | `/documents/upload` | Upload and ingest PDF documents |
| POST | `/chat/chat` | Ask questions about uploaded documents |

Interactive API documentation is available at:

`http://localhost:8000/docs`

---

## 🧪 Running Tests

Run the backend test suite:

```bash
pytest
```

The test suite covers the core document ingestion and chat API functionality.

### Continuous Integration

DocuMind uses GitHub Actions to automate testing whenever code is pushed to the repository.

This helps maintain code quality and identify issues during development.

---

## 🐳 Docker Deployment

DocuMind includes Docker configuration for containerized development.

Build and start the application:

```bash
docker compose up --build
```

Stop the containers:

```bash
docker compose down
```

---

## 🔄 How DocuMind Works

1. **Upload:** The user uploads a PDF document.
2. **Extract:** PyMuPDF extracts text from individual pages.
3. **Preprocess:** Extracted text is cleaned and normalized.
4. **Chunk:** The content is divided into smaller overlapping chunks.
5. **Embed:** Sentence Transformers converts chunks into vector embeddings.
6. **Store:** ChromaDB stores the embeddings and associated document metadata.
7. **Retrieve:** A user's question is converted into an embedding to find relevant document chunks.
8. **Generate:** The retrieved context is passed to the language model integration.
9. **Respond:** The application returns an answer with relevant source citations.

---

## 🔮 Future Enhancements

- Integration with production-ready LLM providers.
- Persistent user authentication and database-backed account management.
- Multi-document conversations.
- Advanced semantic search and retrieval optimization.
- Conversation history and chat management.
- Support for DOCX, TXT, and additional document formats.
- Improved document metadata and page-level citations.
- Role-based access control.
- Cloud-based document storage.
- Production deployment and monitoring.
- Improved automated testing and code coverage.

---

## 🤝 Contributing

Contributions are welcome!

The development roadmap emphasizes meaningful, incremental improvements through separate Git commits.

Development goals include:

- Modular and maintainable code.
- Improved API architecture.
- Better document processing and retrieval.
- Frontend usability enhancements.
- Automated testing and CI improvements.
- Clear documentation.
- Meaningful Git history with descriptive commit messages.

**Project development target: 50+ meaningful commits**, with each commit representing a genuine feature, improvement, bug fix, test, or documentation update.

---

## 👩‍💻 Author

**Sinchana Poojary**

- GitHub: https://github.com/Sinchu-7

---

## 📄 License

This project is developed for educational and portfolio purposes. A formal open-source license can be added as the project evolves.

---

⭐ If you find DocuMind interesting, consider starring the repository!

**DocuMind – Making Documents Intelligent, One Question at a Time.**
