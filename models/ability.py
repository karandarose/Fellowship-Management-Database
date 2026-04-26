from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma
import uuid

from db import db


class Abilities(db.Model):
    __tablename__ = "Abilities"

    ability_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    hero_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Heroes.hero_id"), nullable=False)
    ability_name = db.Column(db.String(), unique=True, nullable=False)
    power_level = db.Column(db.Integer(), nullable=True)

    hero = db.relationship("Heroes", back_populates="abilities")

    def __init__(self, ability_name, hero_id, power_level=None):
        self.ability_name = ability_name
        self.hero_id = hero_id
        self.power_level = power_level

    def new_ability_obj():
        return Abilities('', None, None)


class AbilitiesSchema(ma.Schema):
    class Meta:
        fields = ['ability_id', 'hero_id', 'ability_name', 'power_level', 'hero']

    ability_id = ma.fields.UUID()
    hero_id = ma.fields.UUID(required=True)
    ability_name = ma.fields.String(required=True)
    power_level = ma.fields.Integer(allow_none=True)

    hero = ma.fields.Nested('HeroesSchema', only=['hero_id', 'hero_name'])


ability_schema = AbilitiesSchema()
abilities_schema = AbilitiesSchema(many=True)