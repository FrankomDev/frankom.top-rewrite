import os

from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template

from frankomtop.routes import admin, main

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

app.register_blueprint(main)
app.register_blueprint(admin, url_prefix="/admin")

@app.errorhandler(404)
def error(e):
    return render_template("404.html"), 404

app.run(debug=True)
