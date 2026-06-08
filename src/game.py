import json

from .world import World
from .player import Player


class Game:
    def __init__(self, world=None):
        self.world = world or World()
        self.player = Player()
        self.running = False

    def start(self):
        self.running = True
        print("Welcome to Open Adventure Game!")
        self.describe()
        while self.running:
            try:
                cmd = input("\n> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
            if not cmd:
                continue
            parts = cmd.split()
            verb = parts[0].lower()
            args = parts[1:]
            if verb in ("quit", "exit"):
                print("Goodbye!")
                self.running = False
            elif verb == "look":
                self.describe()
            elif verb == "go":
                if args:
                    self.move(args[0])
                else:
                    print("Go where?")
            elif verb == "take":
                if args:
                    self.take(" ".join(args))
                else:
                    print("Take what?")
            elif verb in ("inventory", "inv"):
                self.show_inventory()
            elif verb == "save":
                filename = args[0] if args else "savegame.json"
                self.save(filename)
            elif verb == "load":
                filename = args[0] if args else "savegame.json"
                self.load(filename)
            elif verb == "help":
                self.show_help()
            else:
                print("I don't understand that command. Type 'help'.")

    def describe(self):
        room = self.world.rooms.get(self.player.location)
        if not room:
            print("You are nowhere.")
            return
        print(f"\n{room['name']}\n{room['desc']}")
        items = room.get("items") or []
        if items:
            print("You see:", ", ".join(items))

    def move(self, direction):
        room = self.world.rooms.get(self.player.location, {})
        dest = room.get("exits", {}).get(direction)
        if dest:
            self.player.location = dest
            self.describe()
        else:
            print("You can't go that way.")

    def take(self, item):
        room = self.world.rooms.get(self.player.location, {})
        items = room.get("items") or []
        if item in items:
            items.remove(item)
            self.player.inventory.append(item)
            print(f"You take the {item}.")
        else:
            print("There's no", item, "here.")

    def show_inventory(self):
        if self.player.inventory:
            print("You carry:", ", ".join(self.player.inventory))
        else:
            print("You carry nothing.")

    def save(self, filename="savegame.json"):
        data = {
            "player": {"location": self.player.location, "inventory": self.player.inventory},
            "world": self.world.rooms,
        }
        try:
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
            print(f"Saved to {filename}")
        except Exception as e:
            print("Failed to save:", e)

    def load(self, filename="savegame.json"):
        try:
            with open(filename) as f:
                data = json.load(f)
            p = data.get("player", {})
            self.player.location = p.get("location", self.player.location)
            self.player.inventory = p.get("inventory", self.player.inventory)
            self.world.rooms = data.get("world", self.world.rooms)
            print(f"Loaded from {filename}")
            self.describe()
        except Exception as e:
            print("Failed to load:", e)

    def show_help(self):
        print("Commands: look, go <dir>, take <item>, inventory, save [file], load [file], help, quit")
