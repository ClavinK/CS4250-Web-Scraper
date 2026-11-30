'''
Save documents and inverted_index collections
'''

from typing import Any

def save_to_mongo(
    documents: list[dict[str, Any]],
    index_documents: list[dict[str, Any]],
    mongo_uri: str = "mongodb://localhost:27017/",
    database_name: str = "CS4250WebScraper",
) -> None:
    # Import PyMongo when this function is called.
    try:
        from pymongo import MongoClient
    except ImportError as error:
        raise RuntimeError(
            "PyMongo is not installed. Install it with: pip install pymongo"
        ) from error

    # Connect to local MongoDB server
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)

    try:
        # Ping confirms MongoDB server is available before writing
        client.admin.command("ping")

        database = client[database_name]
        documents_collection = database["documents"]
        index_collection = database["inverted_index"]

        # Delete old data so outdated info does not stay in DB
        documents_collection.delete_many({})
        index_collection.delete_many({})

        # Insert the current documents and inverted-index documents
        if documents:
            documents_collection.insert_many(documents)
        if index_documents:
            index_collection.insert_many(index_documents)
    finally:
        client.close()

    print(f"Saved {len(documents)} documents and {len(index_documents)} index terms to MongoDB.")