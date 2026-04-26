from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow

__all__ = ('db', 'ma', 'init_db')

db = SQLAlchemy()
ma = Marshmallow()


def init_db(app=None, db=None):
    if isinstance(app, Flask) and isinstance(db, SQLAlchemy):
        db.init_app(app)
        ma.init_app(app)
    else:
        raise ValueError('cannot init db without db and app objects')
