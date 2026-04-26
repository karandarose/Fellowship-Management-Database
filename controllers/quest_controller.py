from flask import jsonify, request

from db import db
from models.quest import Quests, quest_schema, quests_schema
from models.location import Locations
from models.hero_quest import HeroQuest
from util.reflection import populate_object


def add_quest():
    post_data = request.form if request.form else request.get_json()

    new_quest = Quest.new_quest_obj()
    populate_object(new_quest, post_data)

    try:
        db.session.add(new_quest)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to create quest: {e}"}), 400
    
    return jsonify({"message": "quest created", "result": quest_schema.dump(new_quest)}), 201


def get_quests():
    quest_query = db.session.query(Quest).all()

    if not quest_query:
        return jsonify({"message": "no quests found"}), 404
    
    return jsonify({"message": "quests found", "results": quests_schema.dump(quest_query)}), 200


def get_quests_by_difficulty(difficulty_level):
    quest_query = db.session.query(Quest).filter(Quest.difficulty == difficulty_level).all()
    if not quest_query:
        return jsonify({"message": f"no quests found with difficulty {difficulty_level}"}), 404
    return jsonify({"message": "quests found", "results": quests_schema.dump(quest_query)}), 200


def get_quest_by_id(quest_id):
    quest_query = db.session.query(Quest).filter(Quest.quest_id == quest_id).first()
    if not quest_query:
        return jsonify({"message": "quest not found"}), 404
    return jsonify({"message": "quest found", "result": quest_schema.dump(quest_query)}), 200


def update_quest_by_id(quest_id):
    post_data = request.form if request.form else request.get_json()
    quest_query = db.session.query(Quest).filter(Quest.quest_id == quest_id).first()
    if not quest_query:
        return jsonify({"message": "quest not found"}), 404

    populate_object(quest_query, post_data)
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to update quest: {e}"}), 400
    
    return jsonify({"message": "quest updated", "result": quest_schema.dump(quest_query)}), 200


def complete_quest(quest_id):
    quest_query = db.session.query(Quest).filter(Quest.quest_id == quest_id).first()
    if not quest_query:
        return jsonify({"message": "quest not found"}), 404

    quest_query.is_completed = True
    db.session.commit()
    return jsonify({"message": "quest marked completed", "result": quest_schema.dump(quest_query)}), 200


def delete_quest_by_id(quest_id):
    quest_query = db.session.query(Quest).filter(Quest.quest_id == quest_id).first()
    if not quest_query:
        return jsonify({"message": "quest not found"}), 404

    try:
        db.session.delete(quest_query)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to delete quest: {e}"}), 400
    
    return jsonify({"message": "quest deleted"}), 200
