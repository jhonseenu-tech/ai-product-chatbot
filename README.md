# AI Product Enquiry Chatbot

A Retrieval-Augmented Generation (RAG) based AI chatbot that enables customers to retrieve product information from uploaded PDF catalogues using natural language queries.

## Features

- PDF catalogue upload and text extraction
- Product-based document chunking
- Semantic search using vector embeddings
- Persistent FAISS vector storage
- Gemini-powered answer generation
- Source filename and page number references
- Unknown question handling
- Interactive Streamlit chat interface
- Backend connection monitoring
- Session-based chat history

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API backend |
| Streamlit | Frontend interface |
| Google Gemini | LLM and embeddings |
| LangChain | AI model integration |
| FAISS | Vector similarity search |
| PyPDF | PDF text extraction |
| NumPy | Vector processing |

## Application Architecture

```text
Customer
   |
Streamlit Frontend
   |
FastAPI REST API
   |
RAG Service
   |
   +-- Gemini Embeddings
   +-- FAISS Vector Search
   +-- Gemini LLM
   |
Generated Answer with Source
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and configure your Google Gemini API key.

```env
GOOGLE_API_KEY=your_google_api_key_here
```

## Run the Application

Start the FastAPI backend:

```bash
uvicorn main:app --reload --port 8000
```

Start the Streamlit frontend in another terminal:

```bash
streamlit run frontend.py
```

Frontend: http://localhost:8501

API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Backend health check |
| POST | /upload | Upload and process PDF |
| POST | /chat | Generate answers using RAG |

## RAG Workflow

1. Upload a product catalogue PDF.
2. Extract text using PyPDF.
3. Split text into product-based chunks.
4. Generate document embeddings using Gemini.
5. Store embeddings in FAISS and save metadata.
6. Convert customer questions into embeddings.
7. Retrieve relevant document chunks.
8. Generate context-based answers using Gemini.
9. Return the answer with source references when available.


## Sample Product Catalogue

A fictional manufacturing product catalogue is included
for demonstration and testing purposes.

[Download Sample Product Catalogue](sample_documents/product_catalogue.pdf)

### How to Test

1. Start the FastAPI backend.
2. Start the Streamlit frontend.
3. Upload the sample product catalogue.
4. Click Process PDF.
5. Ask product-related questions.

### Sample Product Information

| Product | Model | Price | Warranty |
|---|---|---|---|
| Industrial Hydraulic Pump | HP-100 | INR 25,000 | 12 months |
| Industrial Air Compressor | AC-200 | INR 45,000 | 24 months |
| Centrifugal Water Pump | WP-300 | INR 15,000 | 18 months |

All product information is fictional and intended
for demonstration purposes only.


## Sample Questions

- What is the price of AC-200?
- What is the warranty of HP-100?
- What is the maximum pressure of HP-100?
- What is the delivery time of WP-300?
- What is the company return policy?

## Optimization

Document embeddings and metadata are stored persistently to avoid regenerating document embeddings for every customer question.

## Current Limitations

- Supports one active PDF catalogue at a time.
- Chunking is designed for the sample product catalogue format.
- Conversation history is displayed in the UI but is not passed to the LLM.
- Authentication and multi-user document isolation are not implemented.
- AI-generated answers may require verification.

## Future Enhancements

- Multiple document support
- Hybrid search
- Conversational memory
- Response caching
- User authentication
- Docker deployment
- Automated testing

## Author

Seenu — Python Backend and Full Stack Developer