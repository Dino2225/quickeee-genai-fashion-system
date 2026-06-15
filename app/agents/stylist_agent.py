import json

import google.generativeai as genai

from app.config.settings import settings
from app.rag.retriever import FashionRetriever


genai.configure(
    api_key=settings.GEMINI_API_KEY
)


class StylistAgent:

    def __init__(self):

        self.retriever = FashionRetriever()

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    def recommend(
        self,
        user_prompt
    ):

        products = self.retriever.retrieve(
            user_prompt
        )

        prompt = f"""
You are a luxury fashion stylist.

USER REQUEST:
{user_prompt}

AVAILABLE PRODUCTS:
{json.dumps(products, indent=2)}

TASK:

1. Select best matching items.
2. Calculate total price.
3. Explain styling choices.

Return JSON ONLY.

Schema:

{{
 "recommended_items": [],
 "total_price": 0,
 "stylist_note": ""
}}
"""

        response = self.model.generate_content(
            prompt
        )

        return response.text