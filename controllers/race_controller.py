from flask import jsonify, request

from db import db
from models.race import Races, race_schema, races_schema
from models.hero import Heroes
from util.reflection import populate_object


def add_race():
    post_data = request.form if request.form else request.get_json()

    new_race = Races.new_race_obj()
    populate_object(new_race, post_data)

    try:
        db.session.add(new_race)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to create race: {e}"}), 400
    
    return jsonify({"message": "race created", "result": race_schema.dump(new_race)}), 201


def get_races():
    race_query = db.session.query(Races).all()

    if not race_query:
        return jsonify({"message": "no races found"}), 404
    
    return jsonify({"message": "races found", "results": races_schema.dump(race_query)}), 200


def get_race_by_id(race_id):
    race_query = db.session.query(Races).filter(Races.race_id == race_id).first()

    if not race_query:
        return jsonify({"message": "race not found"}), 404
    
    return jsonify({"message": "race found", "result": race_schema.dump(race_query)}), 200


def update_race_by_id(race_id):
    post_data = request.form if request.form else request.get_json()
    race_query = db.session.query(Races).filter(Races.race_id == race_id).first()

    populate_object(race_query, post_data)
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to update race: {e}"}), 400
    return jsonify({"message": "race updated", "result": race_schema.dump(race_query)}), 200


def delete_race_by_id(race_id):
    race_query = db.session.query(Races).filter(Races.race_id == race_id).first()
    
    if not race_query:
        return jsonify({"message": "race not found"}), 404

    try:
        db.session.delete(race_query)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to delete race: {e}"}), 400
    
    return jsonify({"message": "race deleted"}), 200