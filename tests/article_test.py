import pytest
from app.author import Author
from app.article import Article
from app.magazine import Magazine

def test_article_creation():
    author = Author("Dave")
    mag = Magazine("TechToday", "Technology")
    art = Article(author, mag, "Future of AI")
    assert art.title == "Future of AI"
    assert art.author == author
    assert art.magazine == mag

def test_article_setters():
    author1 = Author("Eve")
    author2 = Author("Frank")
    mag1 = Magazine("HealthMag", "Health")
    mag2 = Magazine("LifeMag", "Lifestyle")
    art = Article(author1, mag1, "Wellness Tips")

    art.author = author2
    art.magazine = mag2
    assert art.author == author2
    assert art.magazine == mag2

def test_article_invalids():
    author = Author("Grace")
    mag = Magazine("EduMag", "Education")
    with pytest.raises(Exception):
        Article(author, mag, "abc")  # title too short
