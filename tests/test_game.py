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
