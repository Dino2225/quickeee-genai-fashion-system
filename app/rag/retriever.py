from app.rag.vector_store import VectorStore


class FashionRetriever:

    def __init__(self):

        self.db = VectorStore()

    def retrieve(
        self,
        query: str,
        limit: int = 5
    ):

        results = self.db.search(
            query=query,
            limit=limit
        )

        products = []

        docs = results["documents"][0]
        meta = results["metadatas"][0]

        for doc, metadata in zip(
            docs,
            meta
        ):

            products.append(
                {
                    "document": doc,
                    "metadata": metadata
                }
            )

        return products