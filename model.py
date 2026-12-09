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
    release: str
    author: str
    name: str
    id: int

    def __init__(self, name: str, author: str, release: str, id:int=0):
        self.release = release
        self.author = author
        self.name = name
        self.id = id

    def __repr__(self):
        return f"name={self.name}, author={self.author}, release={self.release} id={self.id}"

    def to_dict(self):
        return { "release": self.release,
                "author": self.author,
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
