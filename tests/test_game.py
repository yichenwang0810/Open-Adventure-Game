import json
from pathlib import Path

from src.game import Game


def test_move_and_take_items(tmp_path):
    game = Game()
    assert game.player.location == "village_square"

    game.take("coin")
    assert "coin" in game.player.inventory
    assert "coin" not in game.world.rooms["village_square"].items

    game.move("north")
    assert game.player.location == "forest_entrance"

    game.take("stick")
    assert "stick" in game.player.inventory


def test_use_stick_reveals_mushroom(tmp_path):
    game = Game()
    game.move("north")
    game.take("stick")
    game.use("stick")
    assert "mushroom" in game.world.rooms["forest_entrance"].items


def test_first_questline_gem(tmp_path):
    game = Game()
    # Get mushroom from forest
    game.move("north")
    game.take("stick")
    game.use("stick")
    game.take("mushroom")

    # Trade mushroom for lantern
    game.move("south")
    game.talk("old woman")
    assert "mushroom" not in game.player.inventory
    assert "lantern" in game.player.inventory

    # Use lantern to reveal hidden path
    game.move("north")
    game.move("north")
    game.take("sword")
    game.use("lantern")
    assert game.state["lantern_lit"]

    # Go to hidden grove and use sword to open chest
    game.move("east")
    game.use("sword")
    assert game.state["chest_open"]
    assert "gem" in game.world.rooms["hidden_grove"].items
    game.take("gem")
    assert "gem" in game.player.inventory


def test_second_questline_coal_pickaxe(tmp_path):
    game = Game()
    # Go east to blacksmith shop
    game.move("east")
    assert game.player.location == "blacksmith_shop"

    # Go to mine and get coal
    game.move("east")
    assert game.player.location == "mine_entrance"
    game.move("east")
    assert game.player.location == "mine_interior"
    game.take("coal")
    assert "coal" in game.player.inventory

    # Trade coal for pickaxe with blacksmith
    game.move("west")
    game.move("west")
    game.talk("blacksmith")
    assert "coal" not in game.player.inventory
    assert "pickaxe" in game.player.inventory
    assert game.state["pickaxe_obtained"]


def test_miner_pickaxe_trade(tmp_path):
    game = Game()
    # Simulate having a pickaxe
    game.player.inventory.append("pickaxe")
    game.move("east")
    game.move("east")

    # Trade pickaxe with miner
    game.talk("miner")
    assert "pickaxe" not in game.player.inventory
    assert "coal" in game.player.inventory
    assert game.state["coal_from_miner"]


def test_scholar_gem_trade(tmp_path):
    game = Game()
    # Simulate having the gem
    game.player.inventory.append("gem")
    game.move("east")
    game.move("east")
    game.move("east")
    game.move("north")
    game.move("north")

    # Trade gem with scholar
    assert game.player.location == "tower_interior"
    game.talk("scholar")
    assert "gem" not in game.player.inventory
    assert "book" in game.player.inventory
    assert game.state["scholar_has_gem"]


def test_save_and_load_state(tmp_path):
    game = Game()
    game.take("coin")
    game.move("north")
    game.take("stick")
    game.use("stick")
    game.take("mushroom")

    save_file = tmp_path / "savegame.json"
    game.save(str(save_file))

    restored = Game()
    restored.load(str(save_file))
    assert restored.player.location == game.player.location
    assert set(restored.player.inventory) == set(game.player.inventory)
    assert restored.state == game.state

