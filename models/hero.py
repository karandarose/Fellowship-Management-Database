import uuid
from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma

from db import db


class Heroes(db.Model):
    __tablename__ = "Heroes"

    hero_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    race_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Races.race_id"), nullable=False)
    hero_name = db.Column(db.String(), unique=True, nullable=False)
    age = db.Column(db.Integer(), nullable=True)
    health_points = db.Column(db.Integer(), nullable=True)
    is_alive = db.Column(db.Boolean(), nullable=False, default=True)

    race = db.relationship("Races", back_populates="heroes")
    abilities = db.relationship("Abilities", back_populates="hero", cascade="all, delete-orphan")
    hero_quests = db.relationship("HeroQuest", back_populates="hero", cascade="all, delete-orphan")

    def __init__(self, hero_name, race_id, age=None, health_points=None, is_alive=True):
        self.hero_name = hero_name
        self.race_id = race_id
        self.age = age
        self.health_points = health_points
        self.is_alive = is_alive

    def new_hero_obj():
        return Heroes('', None, None, None, True)


class HeroesSchema(ma.Schema):
    class Meta:
        fields = ['hero_id', 'race_id', 'hero_name', 'age', 'health_points', 'is_alive', 'race', 'abilities', 'hero_quests']

    hero_id = ma.fields.UUID()
    race_id = ma.fields.UUID(required=True)
    hero_name = ma.fields.String(required=True)
    age = ma.fields.Integer(allow_none=True)
    health_points = ma.fields.Integer(allow_none=True)
    is_alive = ma.fields.Boolean(dump_default=True)

    race = ma.fields.Nested('Races')
    abilities = ma.fields.Nested('Abilities', many=True)
    hero_quests = ma.fields.Nested('HeroQuest', many=True)


hero_schema = HeroesSchema()
heroes_schema = HeroesSchema(many=True)