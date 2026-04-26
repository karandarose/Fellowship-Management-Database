import uuid
from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma
from datetime import datetime

from db import db


class HeroQuest(db.Model):
    __tablename__ = "HeroQuest"

    hero_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Heroes.hero_id"), primary_key=True)
    quest_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Quests.quest_id"), primary_key=True)
    date_joined = db.Column(db.DateTime(), nullable=False, default=datetime.utcnow)

    hero = db.relationship("Heroes", back_populates="hero_quests")
    quest = db.relationship("Quests", back_populates="hero_quests")

    def __init__(self, hero_id, quest_id, date_joined=None):
        self.hero_id = hero_id
        self.quest_id = quest_id
        self.date_joined = date_joined or datetime.utcnow()

    def new_hero_quest_obj():
        return HeroQuest(None, None, None)


class HeroQuestSchema(ma.Schema):
    class Meta:
        fields = ['hero_id', 'quest_id', 'date_joined', 'hero', 'quest']

    hero_id = ma.fields.UUID(required=True)
    quest_id = ma.fields.UUID(required=True)
    date_joined = ma.fields.DateTime()

    hero = ma.fields.Nested('HeroesSchema', only=['hero_id', 'hero_name', 'age', 'health_points', 'is_alive'])
    quest = ma.fields.Nested('QuestsSchema', only=['quest_id', 'quest_name', 'difficulty', 'reward_gold', 'is_completed'])


hero_quest_schema = HeroQuestSchema()
hero_quests_schema = HeroQuestSchema(many=True)
