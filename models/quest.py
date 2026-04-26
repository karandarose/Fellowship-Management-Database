import marshmallow as ma
import uuid
from sqlalchemy.dialects.postgresql import UUID

from db import db


class Quests(db.Model):
    __tablename__ = "Quests"

    quest_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    location_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Locations.location_id"), nullable=False)
    quest_name = db.Column(db.String(), unique=True, nullable=False)
    difficulty = db.Column(db.String(), nullable=True)
    reward_gold = db.Column(db.Integer(), nullable=True)
    is_completed = db.Column(db.Boolean(), nullable=False, default=False)

    location = db.relationship("Locations", back_populates="quests")
    hero_quests = db.relationship("HeroQuest", back_populates="quest", cascade="all, delete-orphan")

    def __init__(self, quest_name, location_id, difficulty=None, reward_gold=None, is_completed=False):
        self.quest_name = quest_name
        self.location_id = location_id
        self.difficulty = difficulty
        self.reward_gold = reward_gold
        self.is_completed = is_completed

    def new_quest_obj():
        return Quests('', None, None, None, False)


class QuestsSchema(ma.Schema):
    class Meta:
        fields = ['quest_id', 'location_id', 'quest_name', 'difficulty', 'reward_gold', 'is_completed', 'location', 'hero_quests']

    quest_id = ma.fields.UUID()
    location_id = ma.fields.UUID(required=True)
    quest_name = ma.fields.String(required=True)
    difficulty = ma.fields.String(allow_none=True)
    reward_gold = ma.fields.Integer(allow_none=True)
    is_completed = ma.fields.Boolean(dump_default=False)

    location = ma.fields.Nested('LocationsSchema', only=['location_id', 'location_name', 'danger_level', 'realm_id'])
    hero_quests = ma.fields.Nested('HeroQuestSchema', only=['hero_id', 'date_joined', 'hero'], many=True)


quest_schema = QuestsSchema()
quests_schema = QuestsSchema(many=True)