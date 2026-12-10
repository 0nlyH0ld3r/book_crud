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


# TODO: Make the insert_* funcions receive the item data as a dictionary instead of
# Book | Author
def insert_book(db: DataBase, book: dict):
    with db as (con, cur):
        try:
            author = cur.execute(""" SELECT id FROM authors WHERE name=? """,
                                 (book.get("author"),))
            cur.execute(""" 
                        INSERT INTO books (author_id, release, name) VALUES (?, ?, ?)
                        """, (author, book.get("release"), book.get("name")))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")

            return 400

        except Exception as e:
            print(f"An error has occurred: {e}")

            con.rollback()

            return 400


def insert_author(db: DataBase, author: dict):
    with db as (con, cur):
        try:
            cur.execute(""" INSERT INTO authors (birth, name) VALUES (?, ?) """,
                        (author["birth"], author["name"]))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")

        except Exception as e:
            print(f"An error has occurred: {e}")

            con.rollback()

        return 404

# TODO: Also make the ordenation function (It parses the required ordenation method
# and adds it to the query string). This one is meant for the get_* functions, so
# the server won't have to use its own ordering algorithm implemented in Python. The
# idea is to let the Database do the heavy work (even though the server still load the
# database, so at the end of the day the server is doing the heavy work. But still,
# it's way more optimized than anything i'd do).
# 2026/12/07
def select_parameters(query: str, param: dict, db: DataBase | None = None):
        args = []

        if param.get("id") is not None:
            query += " AND id=?"
            args.append(int(param["id"]))

        if param.get("name") is not None:
            query += " AND name=?"
            args.append(param["name"])

        if param.get("release") is not None:
            query += " AND release=?"
            args.append(param["release"])

        if param.get("birth") is not None:
            query += " AND birth=?"
            args.append(param["birth"])

        if param.get("author") is not None:
            if param["author"] is str and db is not None:
                author = fetch_author(db, {"name": param["author"]})

                if author is not None:
                    author = author.id

                    query += " AND author_id=?"
                    args.append(author)

        if param.get("order_by") is not None:
            match(param["order_by"]):
                case "release":
                    query += " ORDER BY release"
                case "birth":
                    query += " ORDER BY birth"
                case "author":
                    query += " ORDER BY author"
                case "name":
                    query += " ORDER BY name"

            if param.get("order") is not None:
                match(param["order"]):
                    case "asc":
                        query += " ASC"
                    case "desc":
                        query += " DESC"

        return query, tuple(args)


def get_books(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: book.name, author.name, book.release, book.id
        query = """"
                SELECT book.name, author.name, book.release, book.id
                FROM books AS book INNER JOIN authors AS author
                ON book.author_id = author.id
                """
        try:
            query, args = select_parameters(query, params, db)

            book_list = cur.execute(query, args).fetchall()

            if book_list is not None:
                book_list = [Book(*book) for book in book_list]

            return book_list

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")
        except Exception as e:
            print(f"An error has occurred: {e}")


def get_authors(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: name, birth, id
        query = "SELECT name, birth, id FROM authors"
        query, args = select_parameters(query, params)

        try:
            author_list = cur.execute(query, args).fetchall()

            if author_list is not None:
                author_list = [Author(*author) for author in author_list]

            return author_list

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")
        except Exception as e:
            print(f"An error has occurred: {e}")


def fetch_author(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: name, birth, id
        query: str = "SELECT name, birth, id FROM authors WHERE 1=1"

        try:
            query, args = select_parameters(query, params)
            author = cur.execute(query, args).fetchone()

            if author is not None:
                author = Author(*author) 

            return author

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")
        except Exception as e:
            print(f"An error has occurred: {e}")


# TODO: Make the fetch_* functions receive a dict, so
def fetch_book(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: book.name, author.name, book.release, book.id
        query = """
                SELECT book.name, author.name, book.release, book.id
                FROM books as book INNER JOIN authors AS author
                ON book.author_id = author.id
                WHERE 1=1
                """
        query, args = select_parameters(query, params)

        try:

            book = cur.execute(query, args).fetchone()
            if book is not None:
                book = Book(*book)

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")
        except Exception as e:
            print(f"An error has occurred: {e}")
