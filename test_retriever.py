from app.rag.retriever import (
    FashionRetriever
)

retriever = FashionRetriever()

items = retriever.retrieve(
    "summer white shirt"
)

for item in items:

    print(item)
    print()