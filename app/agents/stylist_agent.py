import json

import google.generativeai as genai

from app.config.settings import settings
from app.rag.retriever import FashionRetriever

from app.cache.semantic_cache import (
    get_cached_response,
    save_response
)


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

        # CHECK CACHE FIRST
        cached_response = get_cached_response(
            user_prompt
        )

        if cached_response:

            print(
                "Returning cached response..."
            )

            return cached_response

        # RETRIEVE PRODUCTS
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

        # GEMINI CALL
        response = self.model.generate_content(
            prompt
        )

        # SAVE TO CACHE
        save_response(
            user_prompt,
            response.text
        )

        return response.text