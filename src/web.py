import io
from contextlib import redirect_stdout

from flask import Flask, jsonify, render_template, request

from .game import Game

app = Flask(__name__, template_folder="templates")
game = Game()


def capture_output(action, *args, **kwargs):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        action(*args, **kwargs)
    return buffer.getvalue()


@app.route("/")
def index():
    output = capture_output(game.describe_room)
    return render_template("index.html", initial_output=output)


@app.route("/command", methods=["POST"])
def command():
    data = request.get_json(force=True)
    command_text = data.get("command", "").strip()
    if not command_text:
        return jsonify({"output": "No command entered.", "location": game.player.location, "inventory": []}), 400

    output = capture_output(game.handle_command, command_text)
    inventory = [game.world.items[item_id].name for item_id in game.player.inventory if item_id in game.world.items]
    return jsonify({
        "output": output,
        "location": game.player.location,
        "inventory": inventory,
        "room": game.player.location,
        "state": game.state,
    })


def main():
    app.run(host="0.0.0.0", port=5000)


if __name__ == "__main__":
    main()
