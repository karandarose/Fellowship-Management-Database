from flask import jsonify, request

from db import db
from models.ability import Abilities, ability_schema
from models.hero import Heroes
from util.reflection import populate_object



def add_ability():
    post_data = request.form if request.form else request.get_json()
    if not post_data:
        return jsonify({"message": "request body required"}), 400

    new_ability = Abilities.new_ability_obj()
    populate_object(new_ability, post_data)

    try:
        db.session.add(new_ability)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to create ability: {e}"}), 400
    
    return jsonify({"message": "ability created", "result": ability_schema.dump(new_ability)}), 201


def update_ability_by_id(ability_id):
    post_data = request.form if request.form else request.get_json()
    ability_query = db.session.query(Abilities).filter(Abilities.ability_id == ability_id).first()
    if not ability_query:
        return jsonify({"message": "ability not found"}), 404

    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to update ability: {e}"}), 400
    return jsonify({"message": "ability updated", "result": ability_schema.dump(ability_query)}), 200


def delete_ability_by_id(ability_id):
    ability_query = db.session.query(Abilities).filter(Abilities.ability_id == ability_id).first()
    
    if not ability_query:
        return jsonify({"message": "ability not found"}), 404

    try:
        db.session.delete(ability_query)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to delete product: {e}"}), 400
    return jsonify({"message": "ability deleted"}), 200
