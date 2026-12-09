from model import Author, Book, DataBase
import sqlite3


def start_database(db: DataBase):
    with db as (con, cur):
        cur.execute("PRAGMA foreign_keys = ON")

        cur.execute(
                """
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER NOT NULL UNIQUE,
                    author_id INTEGER NOT NULL,
                    release DATE NOT NULL,
                    name TEXT NOT NULL,

                    PRIMARY KEY(id),

                    FOREIGN KEY (author_id) REFERENCES author(id)
                    ON DELETE CASCADE
               )
               """)

        cur.execute(
                """
                CREATE TABLE IF NOT EXISTS authors (
                    birth DATE NOT NULL,
                    name TEXT NOT NULL,
                    id INTEGER UNIQUE,

                    PRIMARY KEY(id)

                )
                """)

        con.commit()


def insert_book(db: DataBase, book: Book):
    with db as (con, cur):
        try:
            author = cur.execute(""" SELECT id FROM authors WHERE name=? """,
                                 (book.author,))

            cur.execute(""" INSERT INTO books (author_id, release, name)
                        VALUES (?, ?, ?) """, (author, book.release, book.name))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")

            con.rollback()

            return 404



def insert_author(db: DataBase, author: Author):
    with db as (con, cur):
        try:
            cur.execute(""" INSERT INTO authors (birth, name)
                        VALUES (?, ?) """, (author.birth, author.name))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")

            con.rollback()

            return 404

# TODO: Make a function to parsing the query string filter to make it more usable though-
# out the code. The ideia is to make it usable for the get_* and fetch_* functions.
# 2026/12/07

# TODO: Also make the ordenation function (It parses the required ordenation method
# and adds it to the query string). This one is meant for the get_* functions, so
# the server won't have to use its own ordering algorithm implemented in Python. The
# idea is to let the Database do the heavy work (even though the server still load the
# database, so at the end of the day the server is doing the heavy work. But still,
# it's way more optimized than anything i'd do).
# 2026/12/07

def select_parameters(query: str, param: dict, db: DataBase | None = None):
        args = []

        author = param.get("author")

        if author is not None:
            if author is str and isinstance(db, DataBase):
                author = fetch_author(db, {"name": author})

                if author is not None:
                    author = author.id

                    query += " AND author_id=?"
                    args.append(param.get("author"))

        if param.get("id") is not None:
            query += " AND id=?"
            args.append(param.get("id"))

        if param.get("name") is not None:
            query += " AND name=?"
            args.append(param.get("name"))

        if param.get("release") is not None:
            query += " AND release=?"
            args.append(param.get("release"))

        if param.get("birth") is not None:
            query += " AND birth=?"
            args.append(param.get("birth"))

        return query, tuple(args)


def get_books(db: DataBase, params: dict):
    with db as (_, cur):
        query = """"
                SELECT book.id, book.name, author.name, book.release
                FROM books AS book INNER JOIN authors AS author
                ON book.author_id = author.id
                """
        try:
            select_parameters(query, params, db)

            book_list = cur.execute(query).fetchall()

            if book_list is not None:
                book_list = [Book(id=book[0],
                                  name=book[1],
                                  author=book[2],
                                  release=book[3])
                             for book in book_list]

            return book_list

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")

def get_authors(db: DataBase):
    with db as (_, cur):
        query = "SELECT id, name, birth FROM authors"

        try:
            author_list = cur.execute(query).fetchall()

            if author_list is not None:
                author_list = [Author(id=author[0],
                                      name=author[1],
                                      birth=author[2])
                               for author in author_list]

            return author_list

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")



def fetch_author(db: DataBase, params: dict):
    with db as (_, cur):
        query: str = "SELECT id, name, birth FROM authors WHERE 1=1"

        try:
            query, args = select_parameters(query, params)
            author = cur.execute(query, tuple(args)).fetchone()

            if author is not None:
                author = Author(id=author[0], name=author[1], birth=author[2])

            return author

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")

# TODO: Make the fetch_* functions receive a dict, so
def fetch_book(db: DataBase, params: dict):
    with db as (_, cur):
        query = """
                SELECT bookid, book.name, book.release, author.name
                FROM books as book INNER JOIN authors AS author
                ON book.author_id = author.id
                WHERE 1=1
                """
        query, args = select_parameters(query, params)

        try:

            book = cur.execute(query, tuple(args)).fetchone()
            if book is not None:
                book = Book(id=book[0], name=book[1], release=book[2], author=book[3])

        except sqlite3.DatabaseError as exc:
            print(f"An Database exception has occurred: {exc}")
