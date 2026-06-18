# AI Resume Screening System

An AI-powered resume screening system that ranks CVs against a job description using modern Retrieval-Augmented Generation (RAG) techniques.

## Features

- Extract text from PDF resumes
- Clean and preprocess text
- Semantic chunking
- Generate sentence embeddings
- Store embeddings using FAISS
- Retrieve the most relevant CV chunks
- Re-rank results using a Cross Encoder
- Use Google Gemini to select the best candidate

## Project Pipeline

PDF CVs
↓
PDF Parsing
↓
Text Cleaning
↓
Semantic Chunking
↓
Sentence Embeddings
↓
FAISS Vector Search
↓
Cross Encoder Re-ranking
↓
Gemini LLM Decision

## Technologies

- Python
- Sentence Transformers
- FAISS
- pdfplumber
- Google Gemini API
- python-dotenv
- NumPy

## Installation

Clone the repository

```bash
git clone https://github.com/youssefelsayed97/AI-Resume-Screening.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example`.

Run

```bash
python main.py
```

## Environment Variables

```
GENAI_API=your_api_key
CVS_FOLDER=path_to_your_cvs
```

## Project Structure

```
main.py
parser.py
utils.py
semanticChunk.py
embedder.py
ranker.py
llm.py
```

## Future Improvements

- Web Interface
- Batch Processing
- Better Text Cleaning
- Metadata Storage
- Hybrid Search
- Docker Support
