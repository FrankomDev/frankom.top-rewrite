import os

import sqlalchemy as db

username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
address = os.getenv("DB_ADDRESS")
port = os.getenv("DB_PORT")
database = os.getenv("DB_DATABASE")
engine = db.create_engine(f"mysql+pymysql://{username}:{password}@{address}:{port}/{database}")

meta = db.MetaData()

guestbook_table = db.Table(
    'guestbook',
    meta,
    #db.Column('id', db.Integer, primary_key=True, autoincrement=True),
    db.Column('username', db.VARCHAR(55), primary_key=True),
    db.Column('message', db.VARCHAR(255))
)

meta.create_all(engine)


def publish_guestbook(username : str, message : str) -> None:
    statement = guestbook_table.insert().values(username=username, message=message)
    with engine.begin() as conn:
        conn.execute(statement)

def get_guestbook():
    statement = guestbook_table.select()
    with engine.begin() as conn:
        result = conn.execute(statement)
        return result.fetchall()

def delete_guestbook(username : str):
    statement = guestbook_table.delete().where(guestbook_table.c.username == username)
    with engine.begin() as conn:
        conn.execute(statement)

def in_guestbook(username : str) -> bool:
    statement = db.select(guestbook_table.c.username).where(guestbook_table.c.username == username)
    with engine.begin() as conn:
        result = conn.execute(statement).fetchone()
        return result is not None
