import asyncio
from bs4 import BeautifulSoup

from app.scraper.base_scraper import BaseScraper


class HMScraper(BaseScraper):

    async def scrape(self):

        url = "https://www2.hm.com/en_in/men"

        await self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        await asyncio.sleep(8)

        html = await self.page.content()

        with open(
            "hm_debug.html",
            "w",
            encoding="utf-8"
        ) as f:
            f.write(html)

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        print(
            f"Title: {await self.page.title()}"
        )

        print(
            f"Current URL: {self.page.url}"
        )

        links = soup.find_all("a")

        print(
            f"Found {len(links)} links"
        )

        discovered_links = []

        for link in links:

            href = link.get("href")

            if not href:
                continue

            discovered_links.append(href)

        self.save_json(
            discovered_links,
            "hm_links.json"
        )

        print(
            f"Saved {len(discovered_links)} links"
        )


async def main():

    scraper = HMScraper()

    await scraper.initialize()

    try:
        await scraper.scrape()

    finally:
        await scraper.close()


if __name__ == "__main__":
    asyncio.run(main())