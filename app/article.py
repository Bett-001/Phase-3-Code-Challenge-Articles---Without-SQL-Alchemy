# app/author.py
# app/article.py
# app/article.py

# app/article.py

from app.author import Author


class Article:
    all_articles = []

    def __init__(self, author, magazine, title):
        from app.magazine import Magazine
        
        if not isinstance(author, Author):
            raise Exception("author must be an Author instance")
        if not isinstance(magazine, Magazine):
            raise Exception("magazine must be a Magazine instance")
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("Title must be string 5-50 chars")

        self._author = author
        self._magazine = magazine
        self._title = title

        # Link article to author and magazine
        author._articles.append(self)
        magazine._articles.append(self)
        Article.all_articles.append(self)

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise Exception("author must be an Author instance")
        self._author = value

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        from app.magazine import Magazine
        
        if not isinstance(value, Magazine):
            raise Exception("magazine must be a Magazine instance")
        self._magazine = value
