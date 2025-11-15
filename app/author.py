# # app/author.py
# from app.article import Article

# class Author:
#     all_authors = []

#     def __init__(self, name):
#         self.name = name
#         self.articles = []  # Articles written by this author
#         Author.all_authors.append(self)

#     def add_article(self, article):
#         self.articles.append(article)

#     def magazines(self):
#         # Return unique magazines this author has written for
#         return list({article.magazine for article in self.articles})

#     def article_titles(self):
#         return [article.title for article in self.articles]
# app/author.py

# app/author.py


class Author:
    def __init__(self, name):
        if not isinstance(name, str) or len(name) == 0:
            raise Exception("Author name must be a non-empty string")
        self._name = name
        self._articles = []

    @property
    def name(self):
        return self._name

    def __eq__(self, other):
        return isinstance(other, Author) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def add_article(self, magazine, title):
        from app.article import Article
        art = Article(self, magazine, title)
        self._articles.append(art)
        return art

    def articles(self):
        return self._articles

    def magazines(self):
        return list({art.magazine for art in self._articles})

    def topic_areas(self):
        if not self._articles:
            return None
        topics = {art.magazine.category for art in self._articles}
        return list(topics)
