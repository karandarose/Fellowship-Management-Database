from flask import jsonify, request

from db import db
from models.hero import Heroes, hero_schema, heroes_schema
from models.race import Races
from models.quest import Quests
from models.hero_quest import HeroQuest
from models.ability import Abilities
from util.reflection import populate_object

def create_hero():
   post_data = request.form if request.form else request.get_json()

   new_hero = Heroes.new_hero_obj()
   populate_object(new_hero, post_data)

   try:
        db.session.add(new_hero)
        db.session.commit()
   except Exception as e:
        db.session.rollback
        return jsonify({"message" : f"unable to create warranty: {e}"}), 400
   
   return jsonify({"message": "hero created", "result": hero_schema.dump(new_hero)}), 201


def get_all_heroes():
    heroes_query = db.session.query(Heroes).all()

    if not heroes_query:
        return jsonify({"message": "no heroes found"}), 400
    
    return jsonify({"message": "heroes found", "results": heroes_schema.dump(heroes_query)}), 200


def get_alive_heroes():
    heroes_query = db.session.query(Heroes).filter(Heroes.alive == True).all()

    if not heroes_query:
        return jsonify({"message": "no alive heros found"}), 404
    return jsonify({"message": "alive heroes found", "results" : heroes_schema.dump(heroes_query)}), 200

def get_hero(hero_id):
    hero_query = db.session.query(Heroes).filter(Heroes.hero_id == hero_id).first()

    if not hero_query:
        return jsonify({"message": "hero not found"}), 404
    
    return jsonify({"message": "hero found", "result": hero_schema.dump(hero_query)}), 200

def get_hero_quests(hero_id):
    hero_query = db.session.query(Heroes).filter(Heroes.hero_id == hero_id).first()
    if not hero_query:
        return jsonify({"message": "hero not found"}), 404

    quest_list = [hq.quest for hq in hero_query.hero_quests]
    return jsonify({"message": "hero quests found", "results": hero_schema.dump(quest_list)}), 200


def update_hero(hero_id):
    post_data = request.form if request.form else request.get_json()
    hero_query = db.session.query(Heroes).filter(Heroes.hero_id == hero_id).first()
    if not hero_query:
        return jsonify({"message": "hero not found"}), 404

    populate_object(hero_query, post_data)
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to update hero: {e}"}), 400
    return jsonify({"message": "hero updated", "result": hero_schema.dump(hero_query)}), 200


def delete_hero(hero_id):
    hero_query = db.session.query(Heroes).filter(Heroes.hero_id == hero_id).first()

    if not hero_query:
        return jsonify({"message": "hero not found"}), 404

    try:
        db.session.delete(hero_query)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"unable to delete hero: {e}"}), 400

    return jsonify({"message": "hero deleted"}), 200
