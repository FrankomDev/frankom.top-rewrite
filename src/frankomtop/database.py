import os
from datetime import datetime

import sqlalchemy as db

username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
address = os.getenv("DB_ADDRESS")
port = os.getenv("DB_PORT")
database = os.getenv("DB_DATABASE")
engine = db.create_engine(f"mysql+pymysql://{username}:{password}@{address}:{port}/{database}")

meta = db.MetaData()

guestbook_table = db.Table(
    "guestbook",
    meta,
    db.Column("id", db.Integer, primary_key=True, autoincrement=True),
    db.Column("username", db.VARCHAR(55)),
    db.Column("message", db.VARCHAR(255))
)
posts_table = db.Table(
    "posts",
    meta,
    db.Column("id", db.Integer, primary_key=True, autoincrement=True),
    db.Column("date", db.DATE, default=datetime.now().strftime("%Y-%m-%d")),
    db.Column("title", db.VARCHAR(255)),
    db.Column("content", db.TEXT)
)

meta.create_all(engine)

def publish_guestbook(username : str, message : str) -> None:
    statement = guestbook_table.insert().values(username=username, message=message)
    with engine.begin() as conn:
        conn.execute(statement)

def get_guestbook():
    statement = db.select(guestbook_table.c.username, guestbook_table.c.message).order_by(db.desc(guestbook_table.c.id))
    with engine.begin() as conn:
        result = conn.execute(statement)
        return result.fetchall()

def delete_guestbook(username : str) -> None:
    statement = guestbook_table.delete().where(guestbook_table.c.username == username)
    with engine.begin() as conn:
        conn.execute(statement)

def in_guestbook(username : str) -> bool:
    statement = db.select(guestbook_table.c.username).where(guestbook_table.c.username == username)
    with engine.begin() as conn:
        result = conn.execute(statement).fetchone()
        return result is not None


def publish_posts(title : str, content : str) -> None:
    statement = posts_table.insert().values(title=title, content=content)
    with engine.begin() as conn:
        conn.execute(statement)

def get_posts_all():
    statement = db.select(posts_table.c.id, posts_table.c.title, posts_table.c.date).order_by(db.desc(posts_table.c.id))
    with engine.begin() as conn:
        result = conn.execute(statement)
        return result.fetchall()

def get_posts_one(id : int):
    #statement = db.select(posts_table.c.title, posts_table.c.content, posts_table.c.date).where(posts_table.c.id == id)
    statement = posts_table.select().where(posts_table.c.id == id)
    with engine.begin() as conn:
        result = conn.execute(statement).fetchone()
        return result

def delete_posts(id : int) -> None:
    statement = posts_table.delete().where(posts_table.c.id == id)
    with engine.begin() as conn:
        conn.execute(statement)

def edit_posts(id : int, title : str, content : str) -> None:
    statement = posts_table.update().where(posts_table.c.id == id).values(title=title, content=content)
    with engine.begin() as conn:
        conn.execute(statement)
