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

- `look` / `l` — describe the current location
- `go <direction>` — move (north, south, east, west)
- `take <item>` — pick up an object
- `drop <item>` — drop an item you carry
- `use <item>` — use an item from your inventory
- `talk <person>` — speak with someone in the room
- `examine <thing>` — inspect an item, person, or the room
- `inventory` / `inv` — view your inventory
- `map` — show available exits
- `save [file]` — save your game state
- `load [file]` — load a saved game
- `help` — show all commands
- `quit` — exit the game

## Two Questlines

### Questline 1: The Gem (Forest Path)

1. Find a **stick** in the forest entrance
2. Use the stick to reveal a **mushroom** in the forest brush
3. Trade the mushroom with the **Old Woman** in the village for a **lantern**
4. Use the lantern in the deep forest to reveal a hidden path to the east
5. Pick up the **sword** in the deep forest
6. Use the sword in the hidden grove to open a chest and claim the **gem**

**Reward:** The Gem (needed by the Scholar)

### Questline 2: The Pickaxe (Mine Path)

1. Go east from the village square to reach the **Blacksmith's Shop**
2. Continue east to reach the **Mine Entrance** where the **Miner** waits
3. Go deeper into the mine interior to find and take **coal**
4. Return to the blacksmith and trade the coal for a **pickaxe**
5. Take the pickaxe back to the miner
6. The miner will trade his freshly mined coal in return

**Reward:** Coal (can be traded again for other items)

### Questline Convergence: The Scholar

Both questlines lead to the tower where the **Scholar** awaits:

1. From the mine interior, go north to the tower base
2. Pick up the **key** if you encounter it
3. Enter the tower interior
4. Bring the **gem** from questline 1 to the scholar
5. The scholar will trade it for the **ancient book** and a tale of your adventure

## NPCs

- **Old Woman** (Village Square) — Trades mushroom for lantern
- **Blacksmith** (Blacksmith's Shop) — Trades coal for pickaxe
- **Miner** (Mine Entrance) — Trades pickaxe for coal
- **Scholar** (Tower Interior) — Trades gem for ancient book

## Map Overview

```
Village Square
  ├─ North → Forest Entrance → Deep Forest → Hidden Grove
  └─ East → Blacksmith's Shop → Mine Entrance → Mine Interior → Tower Base → Tower Interior
```
