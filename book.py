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


def insert_book(db: DataBase, book: dict):
    with db as (con, cur):
        try:
            cur.execute(""" INSERT INTO books (author_id, release, name) VALUES (?, ?, ?)
                        """, (book.get("author"), book.get("release"), book.get("name")))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")
            con.rollback()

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
            con.rollback()

        except Exception as e:
            print(f"An error has occurred: {e}")
            con.rollback()

        return 404


def author_query_parser(query: str, params: dict):
    args = []

    if params.get("id") is not None:
        query += " AND id=?"
        args.append(int(params["id"]))

    if params.get("name") is not None:
        query += " AND name=?"
        args.append(params["name"])

    if params.get("birth") is not None:
        query += " AND birth=?"
        args.append(params["birth"])

    if params.get("sort_by") is not None:
        match(params["order_by"]):
            case "birth":
                query += " ORDER BY birth"

            case "name":
                query += " ORDER BY name"

        if params.get("order") is not None:
            match(params["order"]):
                case "asc":
                    query += " ASC"

                case "desc":
                    query += " DESC"

    return query, tuple(args)


def book_query_parser(query: str, params: dict):
    args = []

    if params.get("id") is not None:
        query += " AND book.id=?"
        args.append(int(params["id"]))

    if params.get("name") is not None:
        query += " AND book.name=?"
        args.append(params["name"])

    if params.get("release") is not None:
        query += " AND book.release=?"
        args.append(params["release"])

    if params.get("author") is not None:
            query += " AND book.author_id=?"
            args.append(params["author"])

    if params.get("sort_by") is not None:
        match(params["order_by"]):
            case "release":
                query += " ORDER BY book.release"

            case "author":
                query += " ORDER BY author.name"

            case "name":
                query += " ORDER BY book.name"

        if params.get("order") is not None:
            match(params["order"]):
                case "asc":
                    query += " ASC"

                case "desc":
                    query += " DESC"


    return query, tuple(args)


def get_books(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: book.name, author.name, book.release, book.id
        query = """
                SELECT book.name, author.name, book.release, book.id

                FROM books AS book INNER JOIN authors AS author
                ON book.author_id = author.id

                WHERE 1=1
                """
        try:
            query, args = book_query_parser(query, params)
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
        query = "SELECT name, birth, id FROM authors WHERE 1=1"

        try:
            query, args = author_query_parser(query, params)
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
            query, args = author_query_parser(query, params)
            author = cur.execute(query, args).fetchone()

            if author is not None:
                author = Author(*author) 

            return author

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")

        except Exception as e:
            print(f"An error has occurred: {e}")


def fetch_book(db: DataBase, params: dict):
    with db as (_, cur):
        # NOTE: Preserve the order: book.name, author.name, book.release, book.id
        query = """
                SELECT book.name, author.name, book.release, book.id
                FROM books AS book INNER JOIN authors AS author
                ON book.author_id = author.id
                WHERE 1=1
                """
        try:

            query, args = book_query_parser(query, params)
            book = cur.execute(query, args).fetchone()

            if book is not None:
                book = Book(*book)

            return book

        except sqlite3.DatabaseError as exc:
            print(f"A Database exception has occurred: {exc}")

        except Exception as e:
            print(f"An error has occurred: {e}")
