from pymongo import MongoClient

from bm25_ranker import SlideBM25Ranker, run_console_search
from web_scraper import WebScraper


def main():
    # ---------------------------------------------------------
    # MEMBER 1: Crawl the faculty webpages
    # ---------------------------------------------------------
    
    # Initialize web scraper class
    scraper = WebScraper()

    # web_crawler function call, 13 is target number
    scraper.web_crawler(13)
    
    # For testing, and proof that web crawler works
    for number, page in enumerate(scraper.faculty_pages, start=1):
        print(f"{number}. {page['facultyName']}")
        print(f"   URL: {page['url']}")
        print(f"   Content: {page['content']}")
        print("-" * 60)


    # ---------------------------------------------------------
    # MEMBER 2: Create the documents collection records
    # ---------------------------------------------------------
    documents = [
        {
            "_id": document_id,
            "url": page["url"],
            "facultyName": page["facultyName"],
            "content": page["content"],
        }
        for document_id, page in enumerate(scraper.faculty_pages, start=1)
    ]

    client = MongoClient("mongodb://localhost:27017/")
    db = client["CS4250WebScraper"]
    db["documents"].delete_many({})
    if documents:
        db["documents"].insert_many(documents)

    # ---------------------------------------------------------
    # MEMBER 3: Transform the faculty text
    # ---------------------------------------------------------



    # ---------------------------------------------------------
    # MEMBER 4: Build the inverted index
    # ---------------------------------------------------------



    # ---------------------------------------------------------
    # SAVE DATA TO MONGODB
    # ---------------------------------------------------------



    # ---------------------------------------------------------
    # MEMBER 5: Run BM25 ranking
    # ---------------------------------------------------------

    # Run BM25 ranking once 'documents' and 'inverted_index' are populated
    client = MongoClient("mongodb://localhost:27017/")
    db = client["CS4250WebScraper"]
    run_console_search(SlideBM25Ranker(documents_collection=db["documents"], index_collection=db["inverted_index"]), page_size=5)

if __name__ == "__main__":
    main()
