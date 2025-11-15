# Phase 3 Code Challenge – Articles (Without SQLAlchemy)
### By: **Tonny Bett**

This project is a simple, clean Python implementation that models three main components:
Authors, Magazines, and Articles — all without using a database.  
It follows the Phase 3 Code Challenge guidelines, and all tests pass successfully.

---

## What this project is about

The goal was to build a small system that behaves like a publishing platform:

- Authors write articles  
- Magazines publish the articles  
- Articles connect authors to magazines  

Everything is implemented with pure Python classes, validations, and instance tracking.

---

## Project Structure

app/
│── author.py
│── article.py
└── magazine.py

tests/
│── author_test.py
│── article_test.py
└── magazine_test.py

---

## Class Summary

### Author
Represents someone who writes articles.  
An author can:
- View all articles they have written  
- See which magazines they have contributed to  
- Create a new article through `add_article()`  
- View topic areas associated with the magazines they write for  

---

### Magazine
Represents a magazine that can hold multiple articles from different authors.  
A magazine can:
- List all published articles  
- List all contributing authors  
- Display all titles of its articles  
- Identify authors who have written at least two articles for it  
- Provide a list of top publishers across all magazines  

---

### Article
Represents an individual published article.  
Each article:
- Belongs to exactly one author  
- Belongs to exactly one magazine  
- Has a title that meets length requirements  

---

## Running the Tests

To run all tests:

```bash
python -m pytest -v
A successful run should show:

Copy code
9 passed
Example Usage
python
Copy code
from app.author import Author
from app.magazine import Magazine
from app.article import Article

tonny = Author("Tonny Bett")
mag = Magazine("TechMag", "Technology")

article = Article(tonny, mag, "AI in 2025")

print(tonny.articles())
print(mag.contributors())
#About the Developer
Tonny Bett
A Python developer focused on building clean, understandable, and functional code.

#Note
This project was built for learning purposes and follows the exact requirements of the Phase 3 Python Code Challenge.

Copy code

---

If you'd like it shorter, more formal, or formatted differently, just tell me.






