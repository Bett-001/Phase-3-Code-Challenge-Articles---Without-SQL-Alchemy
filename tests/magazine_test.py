import pytest
from app.author import Author
from app.article import Article
from app.magazine import Magazine

def test_magazine_creation():
    mag = Magazine("TechMag", "Tech")
    assert mag.name == "TechMag"
    assert mag.category == "Tech"

    mag.name = "NewTech"
    mag.category = "Science"
    assert mag.name == "NewTech"
    assert mag.category == "Science"

    with pytest.raises(Exception):
        Magazine("", "Tech")
    with pytest.raises(Exception):
        Magazine("X", "")

def test_articles_and_contributors():
    a1 = Author("Alice")
    a2 = Author("Bob")
    mag = Magazine("TechMag", "Tech")

    art1 = Article(a1, mag, "AI in 2025")
    art2 = Article(a1, mag, "Future Robotics")
    art3 = Article(a2, mag, "Quantum Computing")
    art4 = Article(a2, mag, "Cybersecurity")
    art5 = Article(a2, mag, "Networking Basics")

    assert set(mag.articles()) == {art1, art2, art3, art4, art5}
    assert set(mag.contributors()) == {a1, a2}
    assert set(mag.article_titles()) == {art1.title, art2.title, art3.title, art4.title, art5.title}
    assert set(mag.contributing_authors()) == {a2}

def test_top_publisher():
    mag1 = Magazine("Mag1", "A")
    mag2 = Magazine("Mag2", "B")
    a1 = Author("A1")

    # Titles fixed to 5+ characters
    Article(a1, mag1, "Title One")
    Article(a1, mag1, "Another Title")
    Article(a1, mag2, "Interesting Read")
    Article(a1, mag2, "Magazine Article")

    top_pub = Magazine.top_publishers()
    assert top_pub[0].name == "Mag1"
