import uuid
from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma

from db import db


class Locations(db.Model):
    __tablename__ = "Locations"

    location_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    realm_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Realms.realm_id"), nullable=False)
    location_name = db.Column(db.String(), unique=True, nullable=False)
    danger_level = db.Column(db.Integer(), nullable=True)

    realm = db.relationship("Realms", back_populates="locations")
    quests = db.relationship("Quests", back_populates="location")

    def __init__(self, location_name, realm_id, danger_level=None):
        self.location_name = location_name
        self.realm_id = realm_id
        self.danger_level = danger_level

    def new_location_obj():
        return Locations('', None, None)


class LocationsSchema(ma.Schema):
    class Meta:
        fields = ['location_id', 'realm_id', 'location_name', 'danger_level', 'realm', 'quests']

    location_id = ma.fields.UUID()
    realm_id = ma.fields.UUID(required=True)
    location_name = ma.fields.String(required=True)
    danger_level = ma.fields.Integer(allow_none=True)

    realm = ma.fields.Nested('RealmsSchema', only=['realm_id', 'realm_name', 'ruler'])
    quests = ma.fields.Nested('QuestsSchema', only=['quest_id', 'quest_name', 'difficulty', 'reward_gold', 'is_completed'], many=True)


location_schema = LocationsSchema()
locations_schema = LocationsSchema(many=True)