import json

from app.rag.vector_store import (
    VectorStore
)


def build_document(
    product
):

    return f"""
Name: {product.get('title', '')}

Category: {product.get('category', '')}

Description:
{product.get('description', '')}
"""


def main():

    vector_store = VectorStore()

    with open(
        "data/products.json",
        encoding="utf-8"
    ) as file:

        products = json.load(file)

    indexed = 0

    for product in products:

        document = build_document(
            product
        )

        metadata = {
            "price": float(
                product.get(
                    "price",
                    0
                )
            ),
            "category": product.get(
                "category",
                "unknown"
            )
        }

        vector_store.add_document(
            product_id=str(
                product["id"]
            ),
            document=document,
            metadata=metadata
        )

        indexed += 1

    print(
        f"Indexed {indexed} products"
    )


if __name__ == "__main__":
    main()