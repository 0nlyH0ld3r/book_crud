import sqlite3

# Criando author
class Author:
    birth: str
    name: str
    id: int

    def __init__(self, name: str, birth: str, id: int=0):
        self.birth = birth
        self.name = name
        self.id = id

    def __repr__(self):
        return f"name={self.name}, birth={self.birth} id={self.id}"

    def to_dict(self):
        return { "birth": self.birth,
                "name": self.name,
                id: self.id }

# Criar livro.
class Book:
    book_release: str
    author_name: str
    book_name: str
    author_id: int
    book_id: int

    def __init__(self, book_name: str, author_name: str, book_release: str,
                 book_id: int = 0, author_id: int = 0):

        self.book_release = book_release
        self.author_name = author_name
        self.author_id = author_id
        self.book_name = book_name
        self.book_id = book_id

    def __repr__(self):
        return f"name={self.book_name}, author={self.author_name}, release={self.book_release} id={self.book_id}"

    def to_dict(self):
        return { "release": self.book_release,
                "author": self.author_name,
                "name": self.book_name,
                "id": self.book_id }

# Criar acesso ao banco de dados.

class DataBase:
    db_path: str

    def __init__(self, path):
        self.db_path = path

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()

        return self.connection, self.cursor

    def __exit__(self, *_):
        self.connection.close
        self.cursor.close
