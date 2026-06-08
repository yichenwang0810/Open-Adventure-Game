# Open Adventure Game — Quick Start

Run the game with Python 3.8+ from the repository root:

```bash
python main.py
```

Basic commands:

- `look` — describe the current location
- `go <direction>` — move (e.g. `go north`)
- `take <item>` — pick up an item
- `inventory` or `inv` — list carried items
- `save [file]` / `load [file]` — save or load game state
- `help` — show commands
- `quit` — exit the game

Files added:

- `src/game.py` — game engine
- `src/world.py` — example world data
- `src/player.py` — player state
- `src/cli.py` — CLI entrypoint
- `main.py` — top-level runner

Enjoy expanding the world, adding puzzles, and building a richer adventure!
