# Ragify

Ragify is a backend application for building a Retrieval-Augmented Generation (RAG) workflow for question answering over project documents. It provides a FastAPI service that accepts text and PDF files, stores them by project, processes their content into chunks, and saves those chunks and project metadata in MongoDB.

The project is currently in the document ingestion stage. File upload and processing APIs are implemented, and MongoDB is used to organize projects and their text chunks. Retrieval and answer generation with an AI model are planned for the next stages.

## Features

- Create or reuse a project automatically by project ID.
- Upload `.txt` and `.pdf` files.
- Validate uploaded files by MIME type and size.
- Save uploaded files securely in project-specific directories.
- Extract text from TXT and PDF documents.
- Split document text into configurable chunks with optional overlap.
- Store project and chunk records in MongoDB.
- Optionally reset a project's existing chunks before processing a file again.
- Run the API with FastAPI and automatic interactive API documentation.

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic and Pydantic Settings
- LangChain document loaders and text splitters
- PyPDF
- MongoDB
- Docker Compose

## Requirements

- Python 3.13 or later
- MongoDB, either locally or through Docker Compose
- Docker and Docker Compose for the recommended database setup
- MiniConda or another Python environment manager (optional)

### Install Python using MiniConda

1. Download and install [MiniConda](https://docs.conda.io/projects/miniconda/en/latest/).
2. Create a Python 3.13 environment:

```bash
conda create -n ragify python=3.13
```

3. Activate the environment:

```bash
conda activate ragify
```

You can also use `venv`:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

## Installation

From the project root, enter the application directory:

```bash
cd src
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Create the local environment file:

```bash
cp .env.example .env
```

Review `.env` and update the settings as needed. The default configuration includes:

```env
APP_NAME="ragify"
APP_VERSION="0.1"

FILE_ALLOWED_TYPE=["text/plain","application/pdf"]
FILE_MAX_SIZE=10
FILE_DEFAULT_CHUNK_SIZE=512000

MONGODB_URL="mongodb://localhost:27007"
MONGODB_DATABASE="ragify"
```

`FILE_MAX_SIZE` is measured in megabytes. The MongoDB URL uses port `27007` because that is the port published by the provided Docker Compose configuration.

## Run MongoDB

Start MongoDB from the repository root:

```bash
docker compose -f docker/docker-compose.yml up -d
```

This creates a MongoDB container named `mongodb`, exposes it on port `27007`, and stores its data in `docker/mongodb`.

To stop MongoDB:

```bash
docker compose -f docker/docker-compose.yml down
```

## Run the API

Run the FastAPI application from the `src` directory:

```bash
uvicorn main:app --reload
```

The API will be available at:

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Overview

All data routes use the `/api/v1` prefix.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/` | Returns the application name and version |
| `POST` | `/api/v1/data/Upload/{project_id}` | Uploads a TXT or PDF file |
| `POST` | `/api/v1/data/process/{project_id}` | Processes an uploaded file and stores its chunks |

Example processing request:

```json
{
  "file_id": "random-key-document.txt",
  "chunk_size": 100,
  "chunk_overlap": 20,
  "do_reset": 0
}
```

Set `do_reset` to `1` to delete the existing chunks for the project before inserting new chunks.

## Optional Command-Line Prompt

For a more readable shell prompt:

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```
