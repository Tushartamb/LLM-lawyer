# Lawyer RAG Assistant

An AI-powered legal assistant built with Retrieval-Augmented Generation (RAG). It answers legal questions using legal documents stored in a persistent vector database.

The assistant aims to explain legal topics in plain language and suggest possible next steps. It is an informational tool, not a replacement for a qualified lawyer.

## Features

- **PDF text extraction:** Extract text from legal PDF files stored in the project folder.
- **Text chunking:** Split extracted text into smaller sections for retrieval.
- **Vector search:** Store and search document embeddings using ChromaDB.
- **RAG-based answers:** Provide relevant document passages to the language model as context.
- **Conversational chat interface:** Ask questions through a simple web-based chat UI.
- **Step-by-step guidance:** Generate understandable explanations and possible next actions based on the available information.

> **Important:** This project provides general legal information for learning and assistance. It does not create an advocate-client relationship or replace advice from a qualified legal professional. Verify important information, deadlines, and legal procedures with official sources or a qualified lawyer.

## How it works

1. The developer places legal PDFs in the configured document folder.
2. The backend extracts text from each PDF.
3. The text is divided into smaller chunks.
4. An embedding model converts the chunks into vectors.
5. ChromaDB stores the vectors persistently.
6. When the user asks a question, the retriever searches the local vector database for relevant legal information.
7. The language model uses the question and the retrieved context to generate a clear answer in the chat interface.

## Project structure

Adjust filenames if your implementation differs.

```
lawyer-rag-assistant/
│
├── backend/
│   ├── ingestion/
│   │   ├── pdf_processor.py          # Extracts text from PDF documents
│   │   └── chunking.py               # Splits extracted text into chunks
│   │
│   ├── rag/
│   │   ├── rag_chain.py              # Coordinates retrieval and LLM responses
│   │   └── retriever.py              # Retrieves relevant chunks from ChromaDB
│   │
│   ├── vectorestore/
│   │   └── database.py               # ChromaDB setup and persistent storage
│   │
│   └── main.py                       # FastAPI application entry point
│
├── frontend/
│   ├── index.html                    # Chat interface
│   ├── style.css                     # Frontend styles
│   └── script.js                     # Chat interactions
│
├── docoment/
│   └── pdfs/                         # Local legal PDF documents
│
├── chroma_db/                        # Persistent ChromaDB data
├── .env                              # API keys (never commit)
├── .gitignore
├── requirements.txt
└── README.md
```

## Technology stack

| Technology            | Purpose                                  |
| --------------------- | ---------------------------------------- |
| Python                | Main programming language                |
| FastAPI               | Backend API and application server       |
| LangChain             | RAG and language-model integration       |
| ChromaDB              | Persistent vector database               |
| PyMuPDF (fitz)        | PDF text extraction                      |
| Embedding model       | Converts document chunks into vectors    |
| LLM                   | Generates natural-language answers       |
| HTML, CSS, JavaScript | Chat interface                           |

## Adding documents

Place your legal PDF files directly in:

```
docoment/pdfs/
```

For example:

- `Bharatiya Sakshya Adhiniyam (BSA), 2023.pdf`
- `indian constitution.pdf`

Run the project's ingestion process after adding documents so their text and embeddings are stored in ChromaDB.

## Installation and setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd lawyer-rag-assistant
```

Replace the placeholder with your GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add the keys required by your implementation.

Example:

```env
LLM_API_KEY=your_llm_api_key
```

Replace the placeholder with your actual API key. The variable names must match those used in your Python code. Keep the key private and never commit `.env` to GitHub.

### 5. Add legal documents

Place your PDFs in:

```
docoment/pdfs/
```

### 6. Create or update the vector database

Run the ingestion process used by your project to:

1. Load the PDF documents.
2. Extract their text.
3. Split the text into chunks.
4. Generate embeddings.
5. Store the embeddings in the persistent ChromaDB directory.

Repeat the ingestion process when new documents are added or existing documents are updated.

## Run the application

From the project root, start the FastAPI server:

```bash
uvicorn backend.main:app --reload
```

Open the application in your browser:

- Chat interface: <http://127.0.0.1:8000/>
- FastAPI API documentation: <http://127.0.0.1:8000/docs>

If your FastAPI application uses a different import path or variable name, adjust the command accordingly.

## Persistent vector storage

ChromaDB uses a local persistent directory (for example, `chroma_db/`) to keep embeddings on disk. Stored vectors should remain available after the application or terminal is stopped, provided the same persistence directory is used when the application starts again.

Do not delete the ChromaDB directory unless you intend to rebuild the vector database.

## Example use cases

- Ask questions about the contents of the legal PDFs you have added.
- Retrieve relevant legal provisions from stored documents.
- Understand legal concepts in plain language.
- Explore possible next steps for a legal issue.

## Limitations and responsible use

- Answers depend on the quality, coverage, and freshness of the source documents.
- The model may misunderstand facts or generate incorrect information.
- The assistant may not know all facts or procedural requirements relevant to a user's situation.
- Do not rely on the assistant as the sole source for legal decisions, court filings, or deadlines.
- Protect your documents because they may contain confidential or sensitive information.

## Future improvements

- Add source citations and direct links for retrieved legal provisions.
- Improve retrieval using metadata filtering and hybrid search.
- Add document management, including listing and deleting documents.
- Add conversation history and session management.
- Improve source verification and handling of conflicting information.
- Add automated tests, logging, and stronger file validation.

## Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Submit a pull request describing your changes.

## License

Add the license that applies to this project before publishing or distributing it. Do not assume the project is open source until a license has been selected.
