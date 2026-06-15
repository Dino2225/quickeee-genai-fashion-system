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
        user_prompt: str
    ):

        # CHECK CACHE FIRST
        cached_response = get_cached_response(
            user_prompt
        )

        if cached_response:

            print(
                "Returning cached response..."
            )

            return json.loads(
                cached_response
            )

        # RETRIEVE PRODUCTS
        products = self.retriever.retrieve(
            user_prompt
        )

        prompt = f"""
You are an elite luxury fashion stylist.

USER REQUEST:
{user_prompt}

AVAILABLE PRODUCTS:
{json.dumps(products, indent=2)}

TASK:

1. Select the best matching item(s).
2. Calculate total price.
3. Explain styling choices.
4. Return VALID JSON ONLY.
5. Do not wrap response inside markdown.

Return format:

{{
    "recommended_items": [],
    "total_price": 0,
    "stylist_note": ""
}}
"""

        try:

            response = self.model.generate_content(
                prompt
            )

        except Exception as e:

            print(f"Gemini Error: {e}")

            return {
                "recommended_items": products[:3],
                "total_price": sum(
                    item["metadata"].get("price", 0)
                    for item in products[:3]
                ),
                "stylist_note":
                    "Gemini quota exceeded. Returning retrieval-only recommendations."
            }

        response_text = (
            response.text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        # SAVE CLEAN JSON TO CACHE
        save_response(
            user_prompt,
            response_text
        )

        return json.loads(
            response_text
        )