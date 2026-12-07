# Finlab

Financial search and analysis API built with FastAPI, Qdrant, and Groq, using SEC filings and news.

## Requirements

- Python 3.12+ and [uv](https://docs.astral.sh/uv/getting-started/installation/).
- A Qdrant instance (e.g., [Qdrant Cloud](https://cloud.qdrant.io/)) and a [Groq API key](https://console.groq.com/keys).

## Setup

Install dependencies from the project root:

```bash
uv sync
```

Create a `.env` file in the project root:

```dotenv
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-qdrant-api-key
GROQ_API_KEY=your-groq-api-key
```

## Load data

The scripts use the `financial` collection and the `MSFT` ticker. Before running them, set `EMAIL` in `ingestion/ingestion.py` to identify yourself to the SEC.

Run from the project root, in this order:

```bash
uv run python ingestion/ingestion.py
uv run python ingestion/create-indexes.py
```

To add news (optional):

```bash
uv run python ingestion/news_ingestion.py
```

The first run downloads the embedding models and may take a while.

## Run the API

```bash
uv run fastapi dev
```

Open **http://127.0.0.1:8000/docs** to test:

- `POST /search`: search documents.
- `POST /rag`: generate answers based on documents.
- `POST /agent`: run agent-based financial analysis.

`GET /` returns the API status.
