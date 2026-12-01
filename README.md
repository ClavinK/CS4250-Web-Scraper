<div align="center">

<img src="docs/Banner.jpg" alt="Faculty Research Search Engine banner" width="100%">

# CPP Faculty Research Search Engine

### Search faculty expertise with BM25 ranking.

A vertical search engine that crawls Cal Poly Pomona Biological Sciences faculty webpages, builds an inverted index, and ranks results using BM25.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-4E9F3D?style=for-the-badge" alt="BeautifulSoup">
  <img src="https://img.shields.io/badge/MongoDB-Database-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB">
  <img src="https://img.shields.io/badge/BM25-Information%20Retrieval-6A1B9A?style=for-the-badge" alt="BM25">
</p>

</div>

---

## Project Overview

This project is a vertical search engine for Cal Poly Pomona's Biological Sciences faculty webpages.

The system:

1. Crawls faculty webpages
2. Extracts faculty names, research information, and accolades
3. Processes text using tokenization, stop-word removal, and stemming
4. Builds a term-frequency inverted index
5. Stores documents and index terms in MongoDB
6. Ranks search results using BM25
7. Displays faculty names, scores, URLs, and snippets

The goal is to help users find faculty members whose research interests best match a search query.

## Product Preview

The application runs as an interactive console search tool.

```text
Enter a search query (or type 'exit' to quit).

Search> cancer biology

Query: 'cancer biology' | Page 1 of 1

1. Faculty Member (score: 4.2381)
   URL: https://www.cpp.edu/faculty/...
   Snippet: ...research interests include cancer biology...
```

Results are ranked by BM25 score and displayed five results per page.

## How the Search Engine Works

```text
Faculty Webpages
        ↓
Web Crawler
        ↓
Text Processing
        ↓
Inverted Index
        ↓
MongoDB
        ↓
BM25 Ranking
        ↓
Search Results
```

### Web Crawling

The crawler begins at the Biological Sciences department webpage.

It uses a queue-based frontier and follows links within:

- The Biological Sciences website
- CPP faculty webpages

A page is considered a valid faculty page when its URL begins with `https://www.cpp.edu/faculty/` and it contains an `h1` element with the class `profheader`.

The crawler stops after finding 13 valid faculty pages and clears the remaining URLs from the frontier.

### Text Processing

Each faculty page is transformed using the same pipeline:

- Unicode normalization
- Lowercasing
- Tokenization
- Surface normalization
- Stop-word removal
- Lightweight stemming

The same transformation is applied to indexed documents and user queries so that terms can be matched consistently.

### Inverted Index

The inverted index maps each term to the documents where it appears.

```text
{
  "docId": 1,
  "tf": 3
}
```

Each posting stores a document ID and the term frequency within that document.

### MongoDB Storage

The project stores data in the `CS4250WebScraper` database.

Collections:

- `documents`
- `inverted_index`

The `documents` collection stores faculty information, URLs, and raw content. The `inverted_index` collection stores searchable terms and their postings.

### BM25 Ranking

BM25 calculates a score for each document based on:

- Term rarity across the collection
- Term frequency in the document
- Term frequency in the query
- Document-length normalization

The implementation combines these components as:

```text
score(D, Q) = Σ IDF(t) × document_tf(t) × query_tf(t)
```

Implementation values:

```text
k₁ = 1.2
k₂ = 100
b  = 0.75
```

Documents are sorted by their final score in descending order.

## Features

### Faculty Page Crawler

- Starts from the Biological Sciences department page
- Follows internal Biology and faculty links
- Avoids revisiting URLs
- Detects valid faculty pages
- Collects 13 faculty profiles

### Text Processing

- Lowercase tokenization
- Stop-word removal
- Custom lightweight stemming
- Consistent processing for documents and queries

### Inverted Index

- Stores unique terms
- Records document frequency
- Stores term frequency for each document
- Supports efficient term lookup

### BM25 Ranking

- Uses an unlabeled IDF-like weight
- Applies document-length normalization
- Uses diminishing returns for repeated terms
- Sorts results by relevance score

### Search Results

- Interactive terminal search
- Faculty names
- BM25 scores
- Faculty URLs
- Query-centered snippets
- Five results per page

## Technology

<p align="center">

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge" alt="Requests">
<img src="https://img.shields.io/badge/BeautifulSoup-4E9F3D?style=for-the-badge" alt="BeautifulSoup">
<img src="https://img.shields.io/badge/PyMongo-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="PyMongo">
<img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB">
<img src="https://img.shields.io/badge/BM25-6A1B9A?style=for-the-badge" alt="BM25">

</p>

### Programming Language

- Python

### Web Scraping

- Requests
- BeautifulSoup

### Information Retrieval

- BM25 ranking
- Term-frequency inverted index
- Document-length normalization
- Query-term frequency weighting

### Database

- MongoDB
- PyMongo

### Development Tools

- GitHub
- Visual Studio Code
- MongoDB Compass

## Project Structure

```text
.
├── bm25_ranker.py
├── inverted_index.py
├── main.py
├── result_utils.py
├── save_to_mongo.py
├── text_processing.py
├── web_scraper.py
├── README.md
└── docs/
    └── Banner.jpg
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- MongoDB Community Server
- Git

### Installation

```bash
git clone <repository-url>
cd <project-directory>
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install requests beautifulsoup4 pymongo scikit-learn
```

Make sure MongoDB is running locally at:

```text
mongodb://localhost:27017/
```

### Run the Project

```bash
python main.py
```

The program will:

1. Crawl the faculty webpages
2. Process the extracted text
3. Build the inverted index
4. Save data to MongoDB
5. Start the interactive search console

## Database Configuration

| Setting | Value |
|---|---|
| MongoDB URI | `mongodb://localhost:27017/` |
| Database | `CS4250WebScraper` |
| Documents collection | `documents` |
| Index collection | `inverted_index` |

The crawler and index data are refreshed when the program runs.

## Example Queries

```text
cancer biology
plant ecology
microbiology
genetics
marine biology
evolution
```

The query is processed using the same pipeline applied to the faculty webpages before BM25 ranking is performed.

## Team Contributions

| Area | Main Responsibilities |
|---|---|
| Web Crawling | Faculty webpage discovery and content extraction |
| Text Processing | Tokenization, normalization, stop-word removal, and stemming |
| Inverted Index | Term-frequency postings and index construction |
| MongoDB | Document and inverted-index storage |
| BM25 Ranking | Relevance scoring and result ordering |
| Search Results | Snippets, pagination, and console output |

## Acknowledgments

Created as part of the CS4250 Information Retrieval project at Cal Poly Pomona.