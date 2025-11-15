from app.author import Author
from app.article import Article
from app.magazine import Magazine

# Create authors
a1 = Author("Alice")
a2 = Author("Bob")

# Create magazines
m1 = Magazine("TechToday", "Technology")
m2 = Magazine("HealthMag", "Health")

# Create articles
art1 = Article(a1, m1, "AI in 2025")
art2 = Article(a1, m1, "Future of Robotics")
art3 = Article(a1, m2, "Healthy Eating")
art4 = Article(a2, m1, "Quantum Computing")
art5 = Article(a2, m1, "Cybersecurity Trends")
art6 = Article(a2, m1, "Networking Basics")

# Quick tests
print("Alice's Articles:", [a.title for a in a1.articles()])
print("Bob's Magazines:", [m.name for m in a2.magazines()])
print("Magazine Contributors for TechToday:", [c.name for c in m1.contributors()])
print("Top Publisher Magazine:", Magazine.top_publisher().name)
print("Contributing Authors (more than 2 articles) for TechToday:", [c.name for c in m1.contributing_authors()])
print("Article Titles in HealthMag:", m2.article_titles())
print("Alice's Topic Areas:", a1.topic_areas())
