
class Author:
    def __init__(self, name):
        if not isinstance(name, str) or len(name) == 0:
            raise 
        if hasattr(self, '_name'):
            raise AttributeError
        self._name = name

    @property
    def name(self):
        return self._name

    def articles(self):
        return [article for article in Article._all_articles if article.author == self]

    def magazines(self):
        return list({article.magazine for article in self.articles()})

    def add_article(self, magazine, title):
        return Article(self, magazine, title)

    def topic_areas(self):
        if not self.articles():
            return None
        return list({mag.category for mag in self.magazines()})


class Magazine:
    _all_magazines = []

    def __init__(self, name, category):
        self.name = name
        self.category = category
        Magazine._all_magazines.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 2 <= len(value) <= 16:
            self._name = value
        else:
            raise ValueError

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if isinstance(value, str) and len(value) > 0:
            self._category = value
        else:
            raise ValueError

    def articles(self):
        return [article for article in Article._all_articles if article.magazine == self]

    def contributors(self):
        return list({article.author for article in self.articles()})

    def article_titles(self):
        if not self.articles():
            return None
        return [article.title for article in self.articles()]

    def contributing_authors(self):
        from collections import Counter
        author_count = Counter(article.author for article in self.articles())
        result = [author for author, count in author_count.items() if count > 2]
        return result if result else None

    @classmethod
    def top_publisher(cls):
        if not Article._all_articles:
            return None
        from collections import Counter
        magazine_count = Counter(article.magazine for article in Article._all_articles)
        return magazine_count.most_common(1)[0][0]


class Article:
    _all_articles = []

    def __init__(self, author, magazine, title):
        if not isinstance(author, Author):
            raise TypeError
        if not isinstance(magazine, Magazine):
            raise TypeError
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise ValueError
   
        self._title = title
        self.author = author
        self.magazine = magazine
        Article._all_articles.append(self)

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise TypeError
        self._author = value

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        if not isinstance(value, Magazine):
            raise TypeError
        self._magazine = value