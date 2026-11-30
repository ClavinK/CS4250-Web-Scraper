'''
Term-Frequency Inverted Index
Builds the inverted index from the cleaned tokens
'''

from collections import Counter, defaultdict
from collections.abc import Iterable
from typing import Any


# Build the term-frequency inverted index from document records.
def build_inverted_index(
    # To take in processed document tokens
    documents: Iterable[dict[str, Any]],
) -> list[dict[str, Any]]:
    
    # Store postings grouped by term
    postings_by_term: dict[     # Example: 
        str,                    # "term" : [
        list[dict[str, int]]    #   {"docId": 1, "tf": 3}
    ] = defaultdict(list)       # ]

    # Process each document
    for document in documents:
        # Read doc ID
        doc_id = document.get("_id")

        # Ensuring the documents we get have an ID
        if not isinstance(doc_id, int):
            raise ValueError(
                "Every document must have an integer '_id' or 'docId' before the inverted index is built."
            )

        # Get processed tokens
        tokens = document.get('tokens')

        # Ensure that raw text is not processed, only tokens
        if not isinstance(tokens, list):
            raise ValueError(
                f"Document {doc_id} does not contain the processed 'tokens' field"
            )

        # Count frequency of tokens in curr document
        term_frequencies = Counter(tokens)

        # Create one posting for every unique term
        for term, frequency in term_frequencies.items():
            postings_by_term[term].append(
                {
                    "docId": doc_id, 
                    "tf": frequency
                }
            )

    # Convert grouped terms into MongoDB documents.
    index_documents: list[dict[str, Any]] = []

    for term in sorted(postings_by_term):
        # Sort postings by their doc ID
        postings = sorted(
            postings_by_term[term], 
            key=lambda posting: posting["docId"]
        )

        index_documents.append({
            "term": term, 
            "postings": postings
        })

    return index_documents