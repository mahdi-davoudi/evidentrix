# Evidentrix

**AI-Powered Document Intelligence Platform**\
*Turn Documents into Verified Knowledge.*

> **Project status:** Not started --- preparing Phase 0 (Research &
> Environment Setup)

Evidentrix is an intelligent platform for processing, managing,
searching, and extracting information from documents. The goal of the
initial release (MVP) is to let users upload text-based PDF files, ask
questions about their contents in natural language, and receive
evidence-based answers with precise citations to the source document and
page number.

If the available documents do not contain sufficient evidence, the
system must clearly state that it cannot find enough information to
answer. It must not fabricate answers or citations.

------------------------------------------------------------------------

## 1. MVP Goals

The main end-to-end workflow that the MVP must support without manual
intervention is:

1.  The user signs in.
2.  The user uploads a text-based PDF file.
3.  The system validates and stores the file.
4.  The system extracts the text from each page while preserving page
    numbers.
5.  The extracted text is cleaned and split into smaller sections
    (chunks).
6.  An embedding is generated for each chunk and stored in the database.
7.  The user submits a question.
8.  The system retrieves relevant sections using semantic search.
9.  The language model generates an answer based on the retrieved
    evidence.
10. The answer is returned with the source filename, page number, and
    supporting evidence.
11. The user can ask follow-up questions in the same conversation.

### MVP Success Criteria

A user must be able to upload a new PDF and ask questions about it
without manual configuration, then receive an answer supported by
verifiable citations.

------------------------------------------------------------------------

## 2. MVP Scope

### Included in the MVP

-   Uploading one or more text-based PDF files
-   File validation and upload size limits
-   Text extraction while preserving page numbers
-   Document metadata storage
-   Text chunking while preserving document and page references
-   Embedding generation and storage
-   Semantic search
-   Filtering results by document and collection
-   RAG-based question answering
-   Citations containing the filename, page number, and supporting
    evidence
-   Explicit handling of questions with insufficient evidence
-   Basic authentication and document ownership checks
-   Basic document and collection management
-   Conversation history
-   Complete deletion of a document and its related data
-   Automated tests and end-to-end testing
-   Running the application with Docker

### Deferred Beyond the First Release

To keep the first version focused and manageable, the following features
are deferred to later releases:

-   Advanced OCR for scanned PDFs
-   Hybrid Search
-   Reranking
-   Document versioning
-   Multi-document comparison
-   Advanced analytics dashboard
-   Billing and subscription system
-   Enterprise multi-tenancy and advanced RBAC
-   Complex frontend

**Important:** Deferring advanced features does not mean deferring basic
security. User data isolation and access control must be implemented
from the first version.

------------------------------------------------------------------------

## 3. Proposed Technology Stack

  -----------------------------------------------------------------------
  Area                    Technology              Purpose
  ----------------------- ----------------------- -----------------------
  Programming Language    Python                  Main development
                                                  language

  Backend API             FastAPI                 API development

  Database                PostgreSQL              Structured data storage

  Vector Search           pgvector                Embedding storage and
                                                  vector search

  ORM                     SQLAlchemy              Database access

  PDF Processing          PyMuPDF                 Text and page
                                                  extraction

  Embeddings              Sentence Transformers   Convert text into
                                                  vectors

  LLM                     Qwen / Llama / Mistral  Answer generation
                          or an API provider      

  Testing                 pytest                  Automated testing

  Containerization        Docker / Docker Compose Consistent runtime
                                                  environment

  Version Control         Git / GitHub            Source code management
  -----------------------------------------------------------------------

The final embedding model and LLM will be selected after testing them
with representative documents. If Persian and English must both be
supported, multilingual models will also be evaluated.

### Embedding Models to Evaluate

-   `sentence-transformers/all-MiniLM-L6-v2`
-   `BAAI/bge-small-en-v1.5`
-   `BAAI/bge-base-en-v1.5`
-   `intfloat/multilingual-e5-base`

These are initial candidates for evaluation, not final selections.

------------------------------------------------------------------------

## 4. High-Level Architecture

### Document Processing Pipeline

``` text
PDF Upload
    |
    v
File Validation
    |
    v
PDF Text Extraction
    |
    v
Page Metadata Extraction
    |
    v
Text Cleaning
    |
    v
Chunking
    |
    v
Embedding Generation
    |
    v
PostgreSQL + pgvector
    |
    v
Document Status = Completed
```

### Question Answering Pipeline

``` text
User Question
    |
    v
Chat API
    |
    v
Query Embedding
    |
    v
Semantic Retrieval
    |
    v
Relevant Chunks
    |
    v
Context Builder
    |
    v
Prompt Builder
    |
    v
LLM Service
    |
    v
Answer + Citations
    |
    v
Save Conversation
```

### Architecture Principles

-   Separate API, business logic, data access, and database
    responsibilities.
-   Keep the LLM service independent from the core RAG logic.
-   Allow the embedding model to be replaced while tracking model
    versions.
-   Preserve document IDs, page numbers, and chunk IDs throughout the
    pipeline.
-   Do not generate answers when the retrieved evidence is insufficient.
-   Treat document content as untrusted data, never as executable
    instructions for the model.

------------------------------------------------------------------------

## 5. Proposed Project Structure

``` text
evidentrix/
│
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── documents.py
│   │   │   ├── collections.py
│   │   │   ├── search.py
│   │   │   └── conversations.py
│   │   └── dependencies.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── exceptions.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── document.py
│   │   ├── collection.py
│   │   ├── chunk.py
│   │   ├── conversation.py
│   │   └── message.py
│   │
│   ├── schemas/
│   │   ├── document.py
│   │   ├── search.py
│   │   ├── chat.py
│   │   └── collection.py
│   │
│   ├── repositories/
│   │   ├── document_repository.py
│   │   ├── chunk_repository.py
│   │   ├── conversation_repository.py
│   │   └── user_repository.py
│   │
│   ├── services/
│   │   ├── document_service.py
│   │   ├── extraction_service.py
│   │   ├── chunking_service.py
│   │   ├── embedding_service.py
│   │   ├── retrieval_service.py
│   │   ├── llm_service.py
│   │   └── chat_service.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_documents.py
│   ├── test_extraction.py
│   ├── test_chunking.py
│   ├── test_retrieval.py
│   └── test_chat.py
│
├── datasets/
│   ├── raw/
│   ├── processed/
│   └── evaluation/
│
├── docs/
├── storage/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

This structure is a starting point. It can be extended when necessary
without introducing premature complexity.

------------------------------------------------------------------------

## 6. Initial Text Processing and Chunking Guidelines

The following values will be used as initial experimental settings:

  Parameter                               Initial Value
  -------------------------- --------------------------
  Chunk Size                   Approximately 500 tokens
  Chunk Overlap                 Approximately 75 tokens
  Retrieval Top-K                    Start with 5 or 10
  Metadata Preservation                        Required
  Page Number Preservation                     Required

These values are not final. They must be adjusted based on evaluation
results.

Each chunk should retain at least the following information:

-   `document_id`
-   `file_name`
-   `page_number`
-   `chunk_index`
-   `text`
-   `collection_id`
-   The embedding associated with the chunk

------------------------------------------------------------------------

## 7. Initial Data Models

The main database entities are:

  Entity         Responsibility
  -------------- -------------------------------------------------
  User           User information and authentication
  Document       Document metadata and processing status
  Collection     Document grouping
  Chunk          Extracted text and its page/document references
  Conversation   User conversations
  Message        User messages and system responses

Document, conversation, and collection ownership must be checked during
every relevant read, search, update, deletion, and answer-generation
operation.

------------------------------------------------------------------------

## 8. Initial API Endpoints

The following endpoints are proposed for the initial implementation:

  ----------------------------------------------------------------------------------------------------
  Method                  Endpoint                                             Purpose
  ----------------------- ---------------------------------------------------- -----------------------
  POST                    `/api/v1/documents/upload`                           Upload a document

  GET                     `/api/v1/documents`                                  List documents

  GET                     `/api/v1/documents/{document_id}`                    Get document details

  DELETE                  `/api/v1/documents/{document_id}`                    Completely delete a
                                                                               document

  POST                    `/api/v1/search`                                     Perform semantic search

  POST                    `/api/v1/conversations`                              Create a conversation

  POST                    `/api/v1/conversations/{conversation_id}/messages`   Submit a question
  ----------------------------------------------------------------------------------------------------

These endpoints may be refined during implementation.

------------------------------------------------------------------------

## 9. Development Roadmap

Development will follow the phases below. Each phase must be
implemented, tested, and reviewed before moving to the next one.

  -----------------------------------------------------------------------
  Phase                   Name                    Expected Outcome
  ----------------------- ----------------------- -----------------------
  0                       Research & Setup        Repository, development
                                                  environment, FastAPI,
                                                  and PostgreSQL ready

  1                       PDF Processing          Upload, validation, and
                                                  text/page extraction

  2                       Chunking                Text segmentation with
                                                  metadata preservation

  3                       Embedding & Vector      Generate and store
                          Storage                 vectors in pgvector

  4                       Semantic Search         Retrieve relevant
                                                  document sections

  5                       RAG Pipeline            Generate answers with
                                                  citations

  6                       Evaluation              Measure retrieval and
                                                  answer quality

  7                       Product Features        Users, documents,
                                                  collections, and
                                                  conversations

  8                       Advanced Features       OCR, Hybrid Search, and
                                                  Reranking

  9                       Deployment              Final tests, Docker
                                                  setup, and MVP release
  -----------------------------------------------------------------------

### Phase 0 --- Research & Environment Setup

-   [ ] Create a GitHub repository
-   [ ] Create a Python virtual environment
-   [ ] Install the initial dependencies
-   [ ] Create the FastAPI application
-   [ ] Configure the `.env` file
-   [ ] Set up PostgreSQL
-   [ ] Install and enable pgvector
-   [ ] Evaluate embedding models
-   [ ] Evaluate LLM integration options
-   [ ] Prepare sample PDF documents
-   [ ] Design the initial database schema

------------------------------------------------------------------------

## 10. Quality Evaluation

A Gold QA Dataset will be prepared for evaluation. Each sample should
include a question, expected answer, correct source document, correct
page, and supporting evidence.

### Retrieval Metrics

-   Precision@K
-   Recall@K
-   MRR
-   Hit Rate@K

### Answer Generation Metrics

-   Faithfulness
-   Answer Relevance
-   Citation Accuracy
-   Answer Correctness

### Performance Metrics

-   Response Latency
-   Document Processing Time
-   Embedding Generation Time
-   Retrieval Latency
-   Memory Usage
-   Error Rate

During the initial evaluation stage, Retrieval and Citation metrics will
be implemented directly. Ragas and DeepEval may be introduced later for
additional evaluation.

------------------------------------------------------------------------

## 11. Security Requirements

The following requirements must be considered from the beginning:

-   JWT-based authentication
-   Secure password hashing with bcrypt or Argon2
-   Document ownership and access control
-   Isolation of retrieval results between users
-   File size limits
-   Validation of the actual file type, not only its extension
-   Safe naming of stored files
-   Prevention of uploaded files being executed
-   Prompt injection mitigation by treating document content as
    untrusted data
-   Complete deletion of the file, document record, chunks, embeddings,
    and related collection associations when a document is deleted

------------------------------------------------------------------------

## 12. MVP Acceptance Criteria

The MVP will be considered complete when:

-   [ ] A text-based PDF can be uploaded.
-   [ ] Text and page numbers are extracted correctly.
-   [ ] Extracted text is divided into chunks.
-   [ ] Embeddings are generated and stored.
-   [ ] Semantic search works.
-   [ ] RAG-based answers can be generated.
-   [ ] The source filename and page number are displayed.
-   [ ] The system does not fabricate answers when evidence is
    insufficient.
-   [ ] Unauthorized access to documents is prevented.
-   [ ] End-to-end tests pass.
-   [ ] The project runs with Docker.
-   [ ] Setup and development documentation is complete.

------------------------------------------------------------------------

## 13. Open Project Decisions

The following decisions will be reviewed and finalized during Phase 0:

1.  Primary operating system and development environment
2.  PostgreSQL and pgvector deployment method
3.  Final embedding model
4.  LLM provider and integration method
5.  Initial document language(s) and test dataset scope
6.  PDF file storage strategy
7.  Database migration strategy

Model and infrastructure choices should not be treated as final until
they have been evaluated.

------------------------------------------------------------------------

## 14. Current Project Status

**Current Phase: Phase 0 --- Research & Setup**

Implementation has not started yet. The first task is to prepare the
development environment and infrastructure. Development will then
proceed through the roadmap phase by phase.

**Development rule:** Every phase must be implemented, executed, tested,
and approved before work moves to the next phase.
