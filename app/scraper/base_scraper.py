from abc import ABC, abstractmethod
from playwright.async_api import async_playwright
import asyncio
import json
from pathlib import Path


class BaseScraper(ABC):

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    async def initialize(self):

        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=False
        )

        context = await self.browser.new_context(
            viewport={"width": 1920, "height": 1080},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/136.0.0.0 Safari/537.36"
            )
        )

        self.page = await context.new_page()

    async def auto_scroll(self):

        previous_height = 0

        while True:

            current_height = await self.page.evaluate(
                "document.body.scrollHeight"
            )

            if current_height == previous_height:
                break

            previous_height = current_height

            await self.page.evaluate(
                "window.scrollTo(0, document.body.scrollHeight)"
            )

            await asyncio.sleep(2)

    def save_json(self, data, filename):

        Path("data/raw").mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            f"data/raw/{filename}",
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    async def close(self):

        if self.browser:
            await self.browser.close()

        if self.playwright:
            await self.playwright.stop()

    @abstractmethod
    async def scrape(self):
        pass