import json
from pathlib import Path

import requests


class CatalogLoader:

    URL = "https://dummyjson.com/products?limit=200"

    def fetch_catalog(self):

        response = requests.get(
            self.URL,
            timeout=30
        )

        response.raise_for_status()

        return response.json()["products"]

    def save_catalog(self, products):

        Path("data").mkdir(
            exist_ok=True
        )

        output_file = Path(
            "data/products.json"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                products,
                file,
                indent=4,
                ensure_ascii=False
            )

        return output_file