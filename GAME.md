# Open Adventure Game — Quick Start

Run the game with Python 3.8+ from the repository root:

```bash
python main.py
```

You can also use the package entry point after installing the project:

```bash
python -m src.cli
```

Core commands:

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

Features in this version:

- NPC interaction and dialogue
- Item puzzles that reveal new paths
- Hidden grove unlocked by lantern light
- Chest that opens when used with the sword
- Save/load game state with world persistence

Recommended next expansion ideas:

- Add more rooms and connected areas
- Create additional NPCs with quests
- Build a proper parser for longer commands
- Add a scoring or experience system
- Create a web or GUI front-end
