from model import Author, Book, DataBase
import sqlite3

def start_database(db: DataBase):
    """
    Just some for test. In a real world situation (if somehow I ended up using SQLite),
    this function'd have only some PRAGMA's and stuff, becaused it'd be a pain turning
    every Database setting on if the server goes off anytime.
    """

    with db as (con, cur):
        cur.execute("PRAGMA foreign_keys = ON")

        cur.execute(
                """
                CREATE TABLE IF NOT EXISTS books (
                    book_id INTEGER NOT NULL UNIQUE,
                    author_id INTEGER NOT NULL,
                    book_release DATE NOT NULL,
                    book_name TEXT NOT NULL,

                    PRIMARY KEY(id),

                    FOREIGN KEY (author_id) REFERENCES authors(author_id)
                    ON DELETE CASCADE
               )
               """)

        cur.execute(
                """
                CREATE TABLE IF NOT EXISTS authors (
                    author_birth DATE NOT NULL,
                    author_name TEXT NOT NULL,
                    author_id INTEGER UNIQUE,

                    PRIMARY KEY(id)
                )
                """)

        con.commit()


def insert_book(db: DataBase, book: dict):
    """
    This function inserts into the books' table from the given db (DataBase) the data
    from the book dictionary (Data coming from the register page's HTML form).

    This function catches thrown exceptions and prints them to the terminal.
    """

    with db as (con, cur):
        try:
            cur.execute(""" INSERT INTO books (author_id, book_release, book_name)
                        VALUES (?, ?, ?) """,
                        (book.get("author_id"),
                         book.get("book_release"),
                         book.get("book_name")))

            con.commit()

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")

            con.rollback()

            return 400

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")

            con.rollback()

            return 400


def insert_author(db: DataBase, author: dict):
    """
    This function inserts into the authors' table from the given db (DataBase) data
    from the author dictionary (Data coming from the register page's HTML form).

    This function catches thrown exceptions and prints them to the terminal.
    """

    with db as (con, cur):
        try:
            cur.execute(""" INSERT INTO authors (author_birth, author_name)
                        VALUES (?, ?) """,
                        (author["author_birth"],
                         author["author_name"]))

            con.commit()

            return 201

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")
            con.rollback()

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")
            con.rollback()

        return 404


def query_parser(query: str, params: dict):
    """
    This function parses the dictionary params (mostly a request form from client)
    and appends to the query the desired parameters (such as ordenation and
    statements for the WHERE clause)
    """

    args = []

    if params.get("author_id") is not None:
        args.append(int(params["author_id"]))
        query += " AND author_id=?"

    if params.get("author_name") is not None:
        args.append( "%" + params["author_name"] + "%")
        query += " AND author_name=?"

    if params.get("book_id") is not None:
        args.append(int(params["book_id"]))
        query += " AND book_id=?"

    if params.get("book_name") is not None:
        args.append( "%" + params["book_name"] + "%")
        query += " AND book_name=?"

    if params.get("book_release") is not None:
        args.append(params["book_release"])
        query += " AND book_release=?"

    match(params.get("sort_by")):
        case "book_name":
            query += " ORDER BY book_name"

        case "author_name":
            query += " ORDER BY author_name"

        case "author_birth":
            query += " ORDER BY author_birth"

        case "book_release":
            query += " ORDER BY book_release"

    match(params.get("order")):
        case "asc":
            query += " ASC"

        case "desc":
            query += " DESC"


    return query, tuple(args)


def get_books(db: DataBase, params: dict):
    """
    This function returns a books list from the given db (DataBase), or None if
    nothing was found (or something just gone wrong).

    This function catches thrown exceptions and prints them to the terminal.
    """

    with db as (_, cur):
        query = """
                SELECT book_name, author_name, book_release, book_id, author_id
                FROM books INNER JOIN authors USING (author_id) WHERE 1=1
                """

        try:
            query, args = query_parser(query, params)
            book_list = cur.execute(query, args).fetchall()

            if book_list is not None:
                book_list = [Book(
                        book_name = book[0],
                        author_name = book[1],
                        book_release = book[2],
                        book_id = book[3],
                        author_id = book[4]
                    ) for book in book_list]

            return book_list

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")


def get_authors(db: DataBase, params: dict):
    """
    This function returns an author list from the given db (DataBase), or None if
    nothing was found (or something just gone wrong).

    This function catches thrown exceptions and prints them to the terminal.
    """

    with db as (_, cur):
        query = "SELECT author_name, author_birth, author_id FROM authors WHERE 1=1"

        try:
            query, args = query_parser(query, params)
            author_list = cur.execute(query, args).fetchall()

            if author_list is not None:
                author_list = [Author(
                        name = author[0],
                        birth = author[1],
                        id = author[2]
                    ) for author in author_list]

            return author_list

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")


def fetch_author(db: DataBase, params: dict):
    with db as (_, cur):
        query: str = "SELECT author_name, author_birth, author_id FROM authors WHERE 1=1"

        try:
            query, args = query_parser(query, params)
            author = cur.execute(query, args).fetchone()

            if author is not None:

                author = Author(name = author[0], birth = author[1], id = author[2])

            return author

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")


def fetch_book(db: DataBase, params: dict):
    with db as (_, cur):
        query = """
                SELECT book_name, author_name, book_release, book_id, author_id
                FROM books INNER JOIN authors USING (author_id) WHERE 1=1
                """

        try:
            query, args = query_parser(query, params)
            book = cur.execute(query, args).fetchone()

            if book is not None:
                book = Book(book_name = book[0], author_name = book[1],
                        book_release = book[2], book_id = book[3], author_id = book[4])

            return book

        except sqlite3.DatabaseError as exc:
            print(f"[LOG] || [A Database exception has occurred: {exc}]")

        except Exception as e:
            print(f"[LOG] || [An exception has occurred: {e}]")
