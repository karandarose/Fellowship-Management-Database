from flask import Flask
import os

from db import db, ma, init_db
from util.blueprints import register_blueprints

from models.ability import Abilities, ability_schema, abilities_schema
from models.hero import Heroes, hero_schema, heroes_schema
from models.hero_quest import HeroQuest, hero_quest_schema
from models.location import Locations, location_schema, locations_schema
from models.quest import Quests, quest_schema, quests_schema
from models.race import Races, race_schema, races_schema
from models.realm import Realm, realm_schema, realms_schema


flask_host = os.environ.get("FLASK_HOST")
flask_port = os.environ.get("FLASK_PORT")

database_scheme = os.environ.get("DATABASE_SCHEME")
database_user = os.environ.get("DATABASE_USER")
database_address = os.environ.get("DATABASE_ADDRESS")
database_port = os.environ.get("DATABASE_PORT")
database_name = os.environ.get("DATABASE_NAME")

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = f"{database_scheme}{database_user}@{database_address}:{database_port}/{database_name}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

init_db(app, db)

register_blueprints(app)

def create_tables():
    with app.app_context():
        print("Creating tables...")
        db.create_all()
        print("Tables created successfully")

create_tables()


if __name__ == '__main__':
    app.run(host=flask_host, port=flask_port)
