# Open Adventure Game

A text-based adventure game engine with an open world, NPC interaction, puzzles, save/load support, and extensible content.

## Features

- Multiple rooms with directional movement
- Items to collect, drop, and use
- NPC dialogs and item-based actions
- Hidden areas unlocked through puzzles
- Save and load your game state
- Simple command parser with aliases

## Quick Start

Run the game from the project root:

```bash
python main.py
```

You can also launch via module execution:

```bash
python -m src.cli
```

## Basic Commands

- `look` / `l`
- `go <direction>`
- `take <item>`
- `drop <item>`
- `use <item>`
- `talk <person>`
- `examine <thing>`
- `inventory` / `inv`
- `map`
- `save [file]`
- `load [file]`
- `help`
- `quit`

## Development

Install dev dependencies and run tests:

```bash
python -m pip install -r requirements.txt
pytest
```
