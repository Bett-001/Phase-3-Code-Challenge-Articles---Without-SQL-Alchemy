import pytest
from app.magazine import Magazine
from app.article import Article
from app.author import Author


@pytest.fixture(autouse=True)
def clear_data():
    """Clear all class variables before each test"""
    yield
    # Clear after each test
    Magazine.all_magazines.clear()
    Article.all_articles.clear()
