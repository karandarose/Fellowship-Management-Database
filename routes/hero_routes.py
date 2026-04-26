from flask import Blueprint

import controllers

hero = Blueprint("hero", __name__)


@hero.route("/hero", methods=["POST"])
def add_hero():
    return controllers.add_hero()


@hero.route("/heroes", methods=["GET"])
def get_heroes():
    return controllers.get_heroes()


@hero.route("/heroes/alive", methods=["GET"])
def get_alive_heroes():
    return controllers.get_alive_heroes()


@hero.route("/hero/<hero_id>", methods=["GET"])
def get_hero_by_id(hero_id):
    return controllers.get_hero_by_id(hero_id)


@hero.route("/hero/<hero_id>/quests", methods=["GET"])
def get_hero_quests(hero_id):
    return controllers.get_hero_quests(hero_id)


@hero.route("/hero/<hero_id>", methods=["PUT"])
def update_hero_by_id(hero_id):
    return controllers.update_hero_by_id(hero_id)


@hero.route("/hero/delete/<hero_id>", methods=["DELETE"])
def delete_hero_by_id(hero_id):
    return controllers.delete_hero_by_id(hero_id)