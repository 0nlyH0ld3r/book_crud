import sqlite3

# Criando author
class Author:
    birth: str
    name: str
    id: int

    def __init__(self, name: str, birth: str, id: int=0):
        self.author_birth = birth
        self.author_name = name
        self.author_id = id

    def __repr__(self):
        return f"name={self.author_name}, birth={self.author_birth} id={self.author_id}"

    def to_dict(self):
        return { "birth": self.author_birth,
                "name": self.author_name,
                id: self.author_id }

# Criar livro.
class Book:
    release: str
    name: str
    id: int
    name: str
    author_id: int

    def __init__(self, book_name: str, author_name: str, book_release: str,
                 book_id: int = 0, author_id: int = 0):

        self.release = book_release
        self.name = author_name
        self.author_id = author_id
        self.name = book_name
        self.id = book_id

    def __repr__(self):
        return f"name={self.name}, author={self.name}, release={self.release} id={self.id}"

    def to_dict(self):
        return { "release": self.release,
                "author": self.name,
                "name": self.name,
                "id": self.id }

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
