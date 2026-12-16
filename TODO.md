
- [TODO] Make the register_* functions redirect the user to the registered * page

-----------------------------------------------

- [NOTE] [TODO] Think about making the insert_* functions' code raise exceptions,
so the code bellow (register_* functions) will be forced to handle these expcetions,
making more explicit the "there's margin of error there" to anyone reading.
The ideia is to raise a new exception (FailedToRegister) and raise it. So the
code is supposed to be called:

```
try:
    lib.insert_author(db, request.form)
except FailedToRegister: 
    return render_template("error.html"), 400
```

This way it's more explicit that something failed. Or maybe I just don't handle the
exceptions thrown at book.py to handle them there? Idk. Gotta review and
maybe get some opinions.

-----------------------------------------------

- [X] Verify where the addition of author data to the books is is being used and fill 
were it isn't. When I find where it's being used, I must adjust the routes to optimize 
the use of the author's data. also, some HTML templates may change a bit because most 
attribute names changed.
    - Verify again.

-----------------------------------------------

- [X] Change attribute names for HTML templates (changed stuff from Author and Book, so I must now change there).
    - Check the variables again just in case ;)

-----------------------------------------------

- [X]  Add docstrings for every function inside book.py
    - Forgot to check that one as completed

-----------------------------------------------

- [X]  Improve the error.html template.

-----------------------------------------------

- [X] Search for errors (Especially variable names. I tend to forget to change the variable 
names using the rename feature from my LSP and break some stuff that wouldn't break if
only I had used it, ESPECIALLY on the HTML part. Eyes open and use the damn LSP buf rename keybind).
        - Checking my code at least once when I get to work there won't hurt ;b

-----------------------------------------------

- [X] Make the individual_author's route send the author's book list.
        - Make the HTML able to use the book_list variable sent.
