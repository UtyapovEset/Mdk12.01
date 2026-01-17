import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from parsing.web_parser import HabrParser
from utils.data_saver import DataSaver

def parse_habr_articles():
    parser = HabrParser()
    articles = parser.parse_articles(page_count=2)

    DataSaver.save_to_csv(
        articles,
        'parsing/data/habr_articles.csv'
    )
    DataSaver.print_data_summary(articles, "статей")

    return articles

def main():
    parse_habr_articles()

if __name__ == "__main__":
    main()

