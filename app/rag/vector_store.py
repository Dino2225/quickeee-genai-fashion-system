import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="chroma_db"
        )

        self.collection = (
            self.client.get_or_create_collection(
                name="fashion_products"
            )
        )

    def add_document(
        self,
        product_id,
        document,
        metadata
    ):

        self.collection.add(
            ids=[product_id],
            documents=[document],
            metadatas=[metadata]
        )

    def search(
        self,
        query,
        limit=5
    ):

        return self.collection.query(
            query_texts=[query],
            n_results=limit
        )