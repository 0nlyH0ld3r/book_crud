from flask import Flask, render_template, request
from model import Book, DataBase, Author
import book as lib

# TODO: Create a template for errors. It should not show much, and it must have a variable
# for the error message (The message should be given by the error_parser function).

# TODO: Create a function that parses a status code and render the error template using
# its respective output. Ex: 400 (Bad Request) should say something like:
#
# "Sorry buddy, but we couldn't fetch your request. Maybe you missed something? You
# you try again later."

app = Flask(__name__)
db = DataBase("teste.db")

@app.route("/")
def main_page():
    return render_template("index.html")


@app.route("/authors/register", methods=['POST', 'GET'])
def register_author():
    if request.method == 'POST':
        result = lib.insert_author(db, request.form)

        if result == 400:
            return "<h1>Não funcionou<h1>", 400

        return "<h1>Funcionou</h1>", 201

    return render_template("authors/register.html")


@app.route("/books/register", methods=['POST', 'GET'])
def register_book():
    if request.method == 'POST':
        result = lib.insert_book(db, request.form)

        if result == 400:
            return "<h1>Não funcionou<h1>", 400

        return "<h1>Funcionou</h1>", 201

    return render_template("books/register.html")


@app.route("/authors/<string:author_name>")
def individual_author(author_name):
    author = lib.fetch_author(db, {"name": author_name})

    if not author:
        return "<h1>Error</h1>", 404

    return render_template("authors/author.html", author=author)


@app.route("/books/<int:book_id>")
def individual_book(book_id):
    book = lib.fetch_book(db, {"id": book_id})

    if not book:
        return "<h1>Error</h1>", 404

    return render_template("books/book.html", book=book)

# TODO: Make the listing routes able to work with the ordenation function. You must adjust
# the HTML to make it works, so it may take a while. Still, when the get to work, it'll
# be flawless (at least that's the expectation). Also, sorry FRONTEND. But the BACK one
# is more fun and elegant.

@app.route("/authors")
def author_list():
    author_list = lib.get_authors(db, request.args)

    #TODO: make it to the client can use ordenation filters

    if not author_list:
        return "<h1>Error</h1>", 404

    return render_template("authors/index.html", author_list=author_list)


@app.route("/books")
def book_list():
    book_list = lib.get_books(db, request.args)

    #TODO: make it to the client can use ordenation filters

    if not book_list:
        return "<h1>Error</h1>", 404

    return render_template("books/index.html", book_list=book_list)

