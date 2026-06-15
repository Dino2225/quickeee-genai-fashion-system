from pydantic import BaseModel
from typing import Optional


class Product(BaseModel):

    product_id: str

    brand: str

    name: str

    category: str

    price: float

    image_url: str

    product_url: str

    description: Optional[str] = None

    color: Optional[str] = None

    source: str