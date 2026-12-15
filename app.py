from flask import Flask, render_template, request
from model import DataBase
import book as lib

# TODO
# TODO
# TODO Create a function that parses a status code and render the error template using
# TODO its respective output. Ex: 400 (Bad Request) should say something like:
# TODO
# TODO "Sorry buddy, but we couldn't fetch your request. Maybe you missed something? You
# TODO you try again later."
# TODO
# TODO Filling it with TODOs so I won't forget :b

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

        # FIXME: Por algum motivo não existe mensagem de erro.
        if result == 404:
            return render_template("error.html"), 404

        return "<h1>Funcionou</h1>", 201


    return render_template("authors/register.html")


@app.route("/books/register", methods=['POST', 'GET'])
def register_book():
    if request.method == 'POST':
        result = lib.insert_book(db, request.form)

        if result == 404:
            return render_template("error.html"), 404

        return "<h1>Funcionou</h1>", 201

    author_list = lib.get_authors(db, request.args)

    if not author_list:
        return render_template("error.html"), 404

    return render_template("books/register.html", author_list=author_list)


@app.route("/authors/<int:author_id>")
def individual_author(author_id):
    author = lib.fetch_author(db, {"author_id": author_id})

    book_list = lib.get_books(db, {"author_id": author_id})

    if not author:
        return render_template("error.html"), 404

    # TODO: Make the HTML able to use the book_list variable.
    # the idea is to only display the books' names as a link
    # to their pages.
    return render_template("authors/author.html", author=author, book_list=book_list)


@app.route("/books/<int:book_id>")
def individual_book(book_id):
    book = lib.fetch_book(db, {"book_id": book_id})

    if not book:
        return render_template("error.html"), 404

    return render_template("books/book.html", book=book)


@app.route("/authors")
def author_list():
    author_list = lib.get_authors(db, request.args)

    if not author_list:
        return render_template("error.html"), 404

    return render_template("authors/index.html", author_list=author_list)


@app.route("/books")
def book_list():
    book_list = lib.get_books(db, request.args)

    if not book_list:
        return render_template("error.html"), 404

    return render_template("books/index.html", book_list=book_list)

