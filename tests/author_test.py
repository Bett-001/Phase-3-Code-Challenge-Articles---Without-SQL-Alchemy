import pytest
from app.author import Author
from app.article import Article
from app.magazine import Magazine

def test_author_creation():
    author = Author("Alice")
    assert author.name == "Alice"
    with pytest.raises(Exception):
        Author("")

def test_articles_and_magazines():
    author = Author("Bob")
    mag1 = Magazine("TechMag", "Tech")
    mag2 = Magazine("HealthMag", "Health")
    art1 = Article(author, mag1, "AI Trends")
    art2 = Article(author, mag2, "Healthy Eating")

    assert set(author.articles()) == {art1, art2}
    assert set(author.magazines()) == {mag1, mag2}

def test_add_article_and_topic_areas():
    author = Author("Carol")
    mag = Magazine("ScienceMag", "Science")
    new_art = author.add_article(mag, "New Discoveries")
    assert new_art in author.articles()
    assert author.topic_areas() == ["Science"]
