import uuid
from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma

from db import db

class Realm(db.Model):
    __tablename__ = "Realms"

    realm_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    realm_name = db.Column(db.String(), unique=True, nullable=False)
    ruler = db.Column(db.String())

    locations = db.relationship("Location", back_populates="realm")

    def __init__(self, realm_id, realm_name, ruler):
        self.realm_id = realm_id
        self.realm_name = realm_name
        self.ruler = ruler

    def new_realm_obj():
        return Realm('', None)

class RealmSchema(ma.Schema):
    class Meta:
        fields = ['realm_id', 'realm_name', 'ruler']
    realm_id = ma.fields.UUID()
    realm_name = ma.fields.String()
    ruler = ma.fields.String()

    locations = ma.fields.Nested("LocationSchema", exclude=['realm'])

realm_schema = RealmSchema()
realms_schema = RealmSchema(many=True)
