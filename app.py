from flask import Flask, render_template, request
from model import DataBase
import book as lib

app = Flask(__name__)
db = DataBase("teste.db")

lib.start_database(db)

@app.route("/")
def main_page():
    return render_template("index.html")


@app.route("/authors/register", methods=['POST', 'GET'])
def register_author():
    if request.method == 'POST':
        result = lib.insert_author(db, request.form)

        if result == 400:
            return render_template("register", msg="failed to register your author"), 400

        return render_template("success.html", msg="registered your author"), 201


    return render_template("authors/register.html")

@app.route("/authors/<int:author_id>")
def individual_author(author_id):
    author = lib.fetch_author(db, {"author_id": author_id})

    book_list = lib.get_books(db, {"author_id": author_id, "sort_by": "book_release"})

    if not author:
        return render_template("error.html", msg="failed to fetch author"), 404

    return render_template("authors/author.html", author=author, book_list=book_list)


@app.route("/authors")
def author_list():
    author_list = lib.get_authors(db, request.args)

    if not author_list:
        return render_template("error.html", msg="failed to get the author list"), 404

    return render_template("authors/index.html", author_list=author_list)


@app.route("/books/register", methods=['POST', 'GET'])
def register_book():
    if request.method == 'POST':
        result = lib.insert_book(db, request.form)

        if result == 400:
            return render_template("register", msg="failed to register your book"), 400

        return render_template("success.html", msg="registered your book"), 201

    author_list = lib.get_authors(db, request.args)

    if not author_list:
        return render_template("error.html", msg="failed to render page"), 404

    return render_template("books/register.html", author_list=author_list)


@app.route("/books/<int:book_id>")
def individual_book(book_id):
    book = lib.fetch_book(db, {"book_id": book_id})

    if not book:
        return render_template("error.html", msg="failed to fetch book"), 404

    return render_template("books/book.html", book=book)


@app.route("/books")
def book_list():
    book_list = lib.get_books(db, request.args)

    if not book_list:
        return render_template("error.html", msg="failed to get the book list"), 404

    return render_template("books/index.html", book_list=book_list)

