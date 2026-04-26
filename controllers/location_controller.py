from flask import jsonify, request

from db import db
from models.location import Locations, location_schema, locations_schema
from models.realm import Realm
from models.quest import Quests
from models.hero_quest import HeroQuest
from util.reflection import populate_object


def add_location():
    post_data = request.form if request.form else request.get_json()
    if not post_data:
        return jsonify({"message": "request body required"}), 400

    new_location = Locations.new_location_obj()
    populate_object(new_location, post_data)

    try:
        db.session.add(new_location)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to create location: {e}"}), 400
    return jsonify({"message": "location created", "result": location_schema.dump(new_location)}), 201


def get_locations():
    location_query = db.session.query(Locations).all()
    if not location_query:
        return jsonify({"message": "no locations found"}), 404
    return jsonify({"message": "locations found", "results": locations_schema.dump(location_query)}), 200


def get_location_by_id(location_id):
    location_query = db.session.query(Locations).filter(Locations.location_id == location_id).first()
    if not location_query:
        return jsonify({"message": "location not found"}), 404
    return jsonify({"message": "location found", "result": location_schema.dump(location_query)}), 200


def update_location_by_id(location_id):
    post_data = request.form if request.form else request.get_json()
    location_query = db.session.query(Locations).filter(Locations.location_id == location_id).first()

    if not location_query:
        return jsonify({"message": "location not found"}), 404

    populate_object(location_query, post_data)

    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to update location: {e}"}), 400
    return jsonify({"message": "location updated", "result": location_schema.dump(location_query)}), 200


def delete_location_by_id(location_id):
    location_query = db.session.query(Locations).filter(Locations.location_id == location_id).first()
    if not location_query:
        return jsonify({"message": "location not found"}), 404

    try:
        db.session.delete(location_query)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to delete location: {e}"}), 400
    
    return jsonify({"message": "location deleted"}), 200
