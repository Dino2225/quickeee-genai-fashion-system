from app.rag.vector_store import (
    VectorStore
)

db = VectorStore()

results = db.search(
    "white summer shirt"
)

print(results)