"""
Term-Frequency Inverted Index
Builds the inverted index from the cleaned tokens

V1: 11/28 2:00PM
A temporary tokenizer is included to test the index before Member 3 text transformation file is copmleted.

TODO before final integration:
    - Replace temporary_tokenize with Member 3 text-transformation output
    - Remove assign_document_ids once Member 2 provides document IDs
    - Remove the mock data
    - Confirm the MongoDB database and collection names with team

"""
import re
from collections import Counter, defaultdict
from collections.abc import Iterable
from typing import Any


# Temporary tokenizer for testing
# This is being used because Member 3's text transformation code is not available yet.
# TODO: Delete this function once Member 3 file is done
# TODO: Use Member 3 processed token list, not raw content
def temporary_tokenize(text: str) -> list[str]:
    # Ensure function does not process missing/invalid values.
    if not isinstance(text, str):
        return []

    # Temp fallback: lowercase and remove punctuation from text
    return re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)?", text.lower())


# Create document records with integer IDs
# Crawler returns dicts with no ID
# TODO: delete function when Member 2 assigns IDs in documents collection file and read in the id value.
def assign_document_ids(faculty_pages: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    # Document collction records
    documents: list[dict[str, Any]] = []

    for document_id, page in enumerate(faculty_pages, start=1):
        documents.append(
            {
                "_id": document_id,

                # Values coming from crawler
                "url": page.get("url", ""),
                "facultyName": page.get("facultyName", ""),
                "content": page.get("content", ""),
            }
        )

    return documents


# Build the term-frequency inverted index from document records.
def build_inverted_index(
        
    # Each input document should contain:
    #   tokens: list produced by Member 3's text transformer
    # TODO: remove temporary tokenizer and confirm field names

    documents: Iterable[dict[str, Any]],
    token_field: str = "tokens",
    text_field: str = "content",
    allow_temporary_tokenizer: bool = True,
    
) -> list[dict[str, Any]]:
    postings_by_term: dict[str, list[dict[str, int]]] = defaultdict(list)

    # Process each faculty doc
    for document in documents:
        doc_id = document.get("_id", document.get("docId"))

        if not isinstance(doc_id, int):
            raise ValueError(
                "Every document must have an integer '_id' or 'docId' before the inverted index is built."
            )

        # Cleaned tokens
        supplied_tokens = document.get(token_field)

        if isinstance(supplied_tokens, list):
            tokens = [str(token) for token in supplied_tokens if str(token)]
        # temporary fallback if member 3's file is not available. 
        # TODO: delete
        elif allow_temporary_tokenizer:
            tokens = temporary_tokenize(document.get(text_field, ""))
        else:
            raise ValueError(
                f"Document {doc_id} does not contain '{token_field}'. "
                "Member 3's text-transformation output is required."
            )

        # Count the frequency of the current token in this document.
        term_frequencies = Counter(tokens)

        for term, frequency in term_frequencies.items():
            postings_by_term[term].append(
                {"docId": doc_id, "tf": frequency}
            )

    # Convert the temporary dict into sorted MongoDB documents.
    index_documents = []

    for term in sorted(postings_by_term):
        postings = sorted(postings_by_term[term], key=lambda posting: posting["docId"])
        index_documents.append({"term": term, "postings": postings})

    return index_documents

    
def save_to_mongodb(
    documents: list[dict[str, Any]],
    index_documents: list[dict[str, Any]],
    mongo_uri: str = "mongodb://localhost:27017/",
    database_name: str = "CS4250WebScraper",
) -> None:
    # Replace the projects content with the current crawl.
    # Function not called during import, only when called in main.py to save data to MongoDB
    try:
        from pymongo import MongoClient
    except ImportError as error:
        raise RuntimeError(
            "PyMongo is not installed. Install it with: pip install pymongo"
        ) from error

    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)

    try:
        # Ping confirms MongoDB server is available before writing
        client.admin.command("ping")
        database = client[database_name]

        # Delete old data so outdated info does not stay in DB
        database.documents.delete_many({})
        database.inverted_index.delete_many({})

        # Insert the new documents and inverted-index records
        if documents:
            database.documents.insert_many(documents)
        if index_documents:
            database.inverted_index.insert_many(index_documents)
    finally:
        client.close()


# Print a summary for integration testing
def print_index_summary(index_documents: list[dict[str, Any]]) -> None:
    print(f"Indexed {len(index_documents)} unique terms.")

    # only printing first 10 terms for testing in terminal.
    for item in index_documents[:10]:
        print(f"{item['term']}: {item['postings']}")


if __name__ == "__main__":

    # TODO: Delete mock data
    # Asked ChatGPT to provide mock data to test the index without MongoDB (waiting on other members code for tokens.) 
    sample_pages = [
        {
            "url": "https://www.cpp.edu/faculty/alas/",
            "facultyName": "Professor Alvarez",
            "content": "Biology research focuses on plant ecology and conservation.",
        },
        {
            "url": "https://www.cpp.edu/faculty/parensburger/index.shtml",
            "facultyName": "Professor Parensburger",
            "content": "Research examines animal behavior, ecology, and biodiversity.",
        },
        {
            "url": "https://www.cpp.edu/faculty/nebuckley/",
            "facultyName": "Professor Buckley",
            "content": "Plant biology research includes genetics and environmental science.",
        },
        {
            "url": "https://www.cpp.edu/faculty/jear/index.shtml",
            "facultyName": "Professor Ear",
            "content": "Teaching and research focus on marine biology and conservation.",
        },
        {
            "url": "https://www.cpp.edu/faculty/suryjha/index.shtml",
            "facultyName": "Professor Jha",
            "content": "Research interests include genetics, plants, ecology, and biology.",
        },
        {
            "url": "https://www.cpp.edu/faculty/aklappin/index.shtml",
            "facultyName": "Professor Klappin",
            "content": "Environmental research studies ecosystems, plants, and biodiversity.",
        },
    ]

    #TODO: Delete temp ID assignment when Member 2 provide code
    sample_documents = assign_document_ids(sample_pages)
    
    # Build inverted index
    sample_index = build_inverted_index(sample_documents)

    # Print summary: num total terms.
    print_index_summary(sample_index)
