from flask import Blueprint, abort, make_response, redirect, render_template, request, session

import frankomtop.database as db
from frankomtop.admin import is_password_valid

main = Blueprint("main", __name__)
admin = Blueprint("admin", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/hardware")
def hardware():
    return render_template("hardware.html")

@main.route("/links")
def links():
    return render_template("links.html")

@main.route("/guestbook", methods=['GET', 'POST'])
def guestbook():
    error = ""
    code = 200
    if request.method == "POST":
        username = request.form.get("username")
        message = request.form.get("message")
        username_not_empty = bool(str(username).strip(' '))
        message_not_empty = bool(str(message).strip(' '))

        if len(str(username)) > 50 or len(str(message)) > 250:
            error = "Entry too long!"
            code = 400

        elif username and message and username_not_empty and message_not_empty:
            if db.in_guestbook(username):
                error = "You already posted!"
                code = 400
            else:
                db.publish_guestbook(username, message)
        else:
            error = "Provide username and message!"
            code = 400

    entries = db.get_guestbook()
    response = make_response(render_template("guestbook.html", error=error, entries=entries), code)
    if not error and request.method == "POST":
        response.set_cookie("posted", "1", max_age=120)

    return response

@main.route("/posts", methods=['GET', 'POST'])
def posts():
    # posting is here not in admin one because i wanted it to be like in guestbook but this one requires admin
    if request.method == "POST":
        if session.get("admin"):
            title = request.form.get("title")
            content = request.form.get("content")
            if title and content:
                db.publish_posts(title, content)
                return redirect("/posts")

        return redirect("/admin/login")
    else:
        entries = db.get_posts_all()
        return render_template("posts.html", entries=entries)

@main.route("/posts/<id>")
def post(id):
    entry = db.get_posts_one(id)
    if entry is None:
        #abort(404)
        return redirect("/posts")

    return render_template("post.html", entry=entry)

@admin.route("/login", methods=['GET', 'POST'])
def login():
    error = ""
    code = 200
    if request.method == "POST":
        password = request.form.get("password")
        password_not_empty = bool(str(password).strip(' '))

        if password and password_not_empty:
            if is_password_valid(password):
                session["admin"] = True
                return redirect("/admin/panel")
            else:
                error = "Wrong password!"
                code = 401
        else:
            error = "Provide password!"
            code = 400

    if session.get("admin"):
        return redirect("/admin/panel")

    return render_template("admin/login.html", error=error), code

@admin.route("/panel")
def panel():
    if session.get("admin"):
        return render_template("admin/panel.html")

    return redirect("/admin/login")

@admin.route("/guestbook", methods=['GET', 'POST'])
def admin_guestbook():
    if request.method == "POST":
        username = request.form.get("id")
        if username and session.get("admin"):
            db.delete_guestbook(username)
            return redirect("/admin/guestbook")
    else:
        if session.get("admin"):
            entries = db.get_guestbook()
            return render_template("admin/guestbook.html", entries=entries)

    return redirect("/admin/login")

@admin.route("/posts", methods=['GET', 'POST'])
def admin_posts():
    if request.method == "POST":
        id = request.form.get("id")
        title = request.form.get("title")
        content = request.form.get("content")

        # so yeah the thing here is that if form only provides id it means that its to delete
        # and when it provides all three it means its to update
        if session.get("admin"):
            if title and content and id:
                db.edit_posts(int(id), title, content)
                return redirect("/posts")
            elif id:
                db.delete_posts(int(id))
                return redirect("/admin/posts")
    else:
        if session.get("admin"):
            entries = db.get_posts_all()
            return render_template("admin/posts.html", entries=entries)

    return redirect("/admin/login")

@admin.route("/editor")
def editor():
    if session.get("admin"):
        id = request.args.get("id")
        entry = None
        if id is not None:
            entry = db.get_posts_one(int(id))
        print(entry)
        return render_template("admin/editor.html", entry=entry)

    return redirect("/admin/login")
