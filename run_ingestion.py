from app.ingestion.catalog_loader import CatalogLoader


def main():

    loader = CatalogLoader()

    products = loader.fetch_catalog()

    file_path = loader.save_catalog(
        products
    )

    print(
        f"Saved {len(products)} products to {file_path}"
    )


if __name__ == "__main__":
    main()