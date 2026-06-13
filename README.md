# Open Adventure Game

A text-based adventure game engine with an open world, NPC interaction, puzzles, save/load support, and extensible content.

## Features

- Multiple interconnected rooms forming two distinct quest paths
- Four NPCs with dialogue and item-based quest logic
- Two full questlines that converge at the Scholar's tower
- Item puzzles and world state tracking
- Save and load your game state
- Simple command parser with aliases and contextual descriptions

## Quick Start

Run the game from the project root:

```bash
python main.py
```

You can also launch via module execution:

```bash
python -m src.cli
```

## Two Questlines

### Forest Path: The Gem
Explore the forest, find mushrooms, trade with the old woman for a lantern, unlock the hidden grove, and claim the gem.

### Mine Path: The Pickaxe
Visit the blacksmith and miner, trade coal for a pickaxe, and forge alliances in the mine.

### Convergence: The Scholar
Bring your gem to the scholar in the tower to complete the adventure and receive an ancient book.

## Commands

- `look` / `l` — Describe the current location
- `go <direction>` — Move (north, south, east, west)
- `take <item>` — Pick up an object
- `drop <item>` — Drop an item you carry
- `use <item>` — Use an item from your inventory
- `talk <person>` — Speak with an NPC
- `examine <thing>` — Inspect an item, person, or the room
- `inventory` / `inv` — View your inventory
- `map` — Show available exits
- `save [file]` — Save your game
- `load [file]` — Load a saved game
- `help` — Show all commands
- `quit` — Exit the game

## NPCs

- **Old Woman** — Village Square
- **Blacksmith** — Blacksmith's Shop
- **Miner** — Mine Entrance
- **Scholar** — Tower Interior

## Development

Install dependencies and run tests:

```bash
python -m pip install -r requirements.txt
pytest
```

Start the web interface:

```bash
python -m src.web
```

Then visit `http://127.0.0.1:5000`.

## Project Structure

- `src/game.py` — Main game engine with command parser and quest logic
- `src/world.py` — World data: rooms, NPCs, items
- `src/model.py` — Data classes for Item, NPC, and Room
- `src/player.py` — Player state
- `src/cli.py` — CLI entrypoint
- `main.py` — Top-level runner
- `tests/` — Test suite covering both questlines
