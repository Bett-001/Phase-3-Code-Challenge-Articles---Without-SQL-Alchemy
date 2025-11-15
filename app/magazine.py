# class Magazine:
#     all_magazines = []

#     def __init__(self, name, category):
#         if not isinstance(name, str) or not (2 <= len(name) <= 16):
#             raise Exception("Magazine name must be 2-16 chars string")

# app/magazine.py

# app/magazine.py

# app/magazine.py

from app.article import Article

class Magazine:
    all_magazines = []

    def __init__(self, name, category):
        if not isinstance(name, str) or not (2 <= len(name) <= 16):
            raise Exception("Magazine name must be 2-16 chars string")
        if not isinstance(category, str) or len(category) == 0:
            raise Exception("Magazine category cannot be empty")
        self._name = name
        self._category = category
        self._articles = []
        Magazine.all_magazines.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not (2 <= len(value) <= 16):
            raise Exception("Magazine name must be 2-16 chars string")
        self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise Exception("Magazine category cannot be empty")
        self._category = value

    def articles(self):
        return self._articles

    def contributors(self):
        return list({art.author for art in self._articles})

    def article_titles(self):
        if not self._articles:
            return None
        return [art.title for art in self._articles]

    def contributing_authors(self):
        from collections import Counter
        counter = Counter([art.author for art in self._articles])
        authors = [author for author, count in counter.items() if count > 2]
        return authors if authors else None

    @classmethod
    def top_publishers(cls):
        if not cls.all_magazines:
            return None
        max_count = max((len(mag._articles) for mag in cls.all_magazines), default=0)
        if max_count == 0:
            return None
        return [mag for mag in cls.all_magazines if len(mag._articles) == max_count]
