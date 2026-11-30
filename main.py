from pymongo import MongoClient

from web_scraper import WebScraper
from text_processing import transform
from inverted_index import build_inverted_index
from save_to_mongo import save_to_mongo
from bm25_ranker import (
    SlideBM25Ranker, 
    run_console_search,
)


def main():
    # ---------------------------------------------------------
    # MEMBER 1: Crawl the faculty webpages
    # ---------------------------------------------------------
    
    # Initialize web scraper class
    scraper = WebScraper()

    # Crawl until 13 Biology faculty pages are found.
    scraper.web_crawler(13)

    # Ensure 13 pages were crawled.
    print(f"Crawled {len(scraper.faculty_pages)} faculty pages.")

    # # For testing, and proof that web crawler works
    # for number, page in enumerate(scraper.faculty_pages, start=1):
    #     print(f"{number}. {page['facultyName']}")
    #     print(f"   URL: {page['url']}")
    #     print(f"   Content: {page['content']}")
    #     print("-" * 60)


    # ---------------------------------------------------------
    # MEMBER 2: Create the documents collection records
    # ---------------------------------------------------------
    
    # Convert the crawlers faculty pages into document records
    documents = [
        {
            "_id": document_id,
            "url": page["url"],
            "facultyName": page["facultyName"],
            "content": page["content"],
        }
        for document_id, page in enumerate(
            scraper.faculty_pages,
            start=1
        )
    ]

    # Ensure 13 documents were saved.
    print(f"Created {len(documents)} document records.")
    
    # client = MongoClient("mongodb://localhost:27017/")
    # db = client["CS4250WebScraper"]
    # db["documents"].delete_many({})
    # if documents:
    #     db["documents"].insert_many(documents)

    # ---------------------------------------------------------
    # MEMBER 3: Transform the faculty text
    # ---------------------------------------------------------

    # Create a separate list so original docs remain unchanged
    processed_documents = []

    for document in documents:
        # Copy the current original document
        processed_document = document.copy()

        # Transform raw content into tokens
        processed_document['tokens'] = transform(
            document['content']
        )

        processed_documents.append(
            processed_document
        )



    # ---------------------------------------------------------
    # MEMBER 4: Build the inverted index
    # ---------------------------------------------------------

    # Build the index using the processed tokens
    index_documents = build_inverted_index(
        processed_documents
    )



    # ---------------------------------------------------------
    # SAVE DATA TO MONGODB
    # ---------------------------------------------------------

    # Save original documents and the inverted index to MongoDB
    save_to_mongo(
        documents,
        index_documents
    )



    # ---------------------------------------------------------
    # MEMBER 5: Run BM25 ranking
    # ---------------------------------------------------------

    # Run BM25 ranking once 'documents' and 'inverted_index' are populated
    client = MongoClient("mongodb://localhost:27017/")
    db = client["CS4250WebScraper"]

    # Give BM25 access to both collections
    ranker = SlideBM25Ranker(
        documents_collection=db["documents"],
        index_collection=db["inverted_index"]
    )

    # Start terminal search
    run_console_search(
        ranker, 
        page_size=5
    )

    # Close connection after user exists search
    client.close()

if __name__ == "__main__":
    main()
