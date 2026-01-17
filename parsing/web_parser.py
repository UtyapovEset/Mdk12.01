import time
import requests
from typing import List, Dict
from bs4 import BeautifulSoup


class HabrParser:
    def __init__(self):
        self.base_url = "https://habr.com"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

    def parse_articles(self, page_count: int = 1) -> List[Dict]:
        all_articles = []
        print("Начинаем парсинг статей с Habr (без Selenium)...")

        for page_num in range(1, page_count + 1):
            print(f" Страница {page_num}/{page_count}...")
            url = f"{self.base_url}/ru/all/page{page_num}/"

            response = requests.get(url, headers=self.headers, timeout=15)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            articles = self._extract_articles(soup)
            all_articles.extend(articles)

            print(f" Найдено {len(articles)} статей")
            time.sleep(1)

        print(f"\nВсего собрано {len(all_articles)} статей")
        return all_articles

    def _extract_articles(self, soup: BeautifulSoup) -> List[Dict]:
        articles = []
        article_elements = soup.find_all("article")

        for article in article_elements:
            try:
                title_elem = article.find("h2")
                title = title_elem.text.strip() if title_elem else "Без заголовка"

                link_elem = article.find("a", href=True)
                link = self.base_url + link_elem["href"] if link_elem else ""

                author_elem = article.find("a", class_="tm-user-info__username")
                author = author_elem.text.strip() if author_elem else "Неизвестный"

                time_elem = article.find("time")
                pub_time = time_elem["datetime"] if time_elem else ""

                hubs = [
                    hub.text.strip()
                    for hub in article.find_all("a", class_="tm-publication-hub__link")
                ]

                rating_elem = article.find("span", class_="tm-votes-meter__value")
                rating = rating_elem.text.strip() if rating_elem else "0"

                preview_elem = article.find("div", class_="article-formatted-body")
                preview = preview_elem.text.strip() if preview_elem else ""

                articles.append({
                    "title": title,
                    "link": link,
                    "author": author,
                    "publication_time": pub_time,
                    "hubs": ", ".join(hubs[:3]),
                    "rating": rating,
                    "preview": preview[:200] + "..." if len(preview) > 200 else preview,
                    "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S")
                })

            except Exception as e:
                print(f"Ошибка при парсинге статьи: {e}")

        return articles