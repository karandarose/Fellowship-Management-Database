from flask import jsonify, request

from db import db
from models.hero_quest import HeroQuest, hero_quest_schema
from models.hero import Heroes
from models.quest import Quests
from util.reflection import populate_object


def assign_hero_to_quest():
    post_data = request.form if request.form else request.get_json()

    hero_id = post_data.get('hero_id')
    quest_id = post_data.get('quest_id')

    hero_query = db.session.query(Heroes).filter(Heroes.hero_id == hero_id).first()
    quest_query = db.session.query(Quests).filter(Quests.quest_id == quest_id).first()

    if not hero_query or not quest_query:
        return jsonify({"message" : "hero or quest not found"}), 404
    
    if hero_query not in quest_query:
        quest_query.heroes.append(hero_query)
        db.session.commit()

    return jsonify({"message": "hero added to quest", "result": hero_quest_schema.dump(hero_query)}), 201
