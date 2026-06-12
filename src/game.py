import json

from .player import Player
from .world import World


class Game:
    DIRECTION_ALIASES = {
        "n": "north",
        "s": "south",
        "e": "east",
        "w": "west",
        "u": "up",
        "d": "down",
    }

    def __init__(self, world=None):
        self.world = world or World()
        self.player = Player()
        self.running = False
        self.state = {
            "lantern_lit": False,
            "chest_open": False,
            "mushroom_revealed": False,
            "coal_from_miner": False,
            "pickaxe_obtained": False,
            "scholar_has_gem": False,
        }

    def start(self):
        self.running = True
        print("Welcome to Open Adventure Game!")
        print("Type 'help' to see available commands.")
        self.describe_room()
        while self.running:
            try:
                raw = input("\n> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
            if not raw:
                continue
            self.handle_command(raw)

    def handle_command(self, raw_command):
        parts = raw_command.strip().split()
        if not parts:
            return
        verb = parts[0].lower()
        args = parts[1:]

        if verb in ("quit", "exit"):
            print("Goodbye!")
            self.running = False
            return

        if verb in ("look", "l"):
            return self.describe_room()

        if verb in ("go", "move"):
            if not args:
                print("Go where?")
                return
            self.move(args[0].lower())
            return

        if verb in ("take", "get", "grab"):
            if not args:
                print("Take what?")
                return
            self.take(" ".join(args))
            return

        if verb == "drop":
            if not args:
                print("Drop what?")
                return
            self.drop(" ".join(args))
            return

        if verb == "use":
            if not args:
                print("Use what?")
                return
            self.use(" ".join(args))
            return

        if verb == "talk":
            if not args:
                print("Talk to whom?")
                return
            self.talk(" ".join(args))
            return

        if verb == "examine":
            if not args:
                self.describe_room()
                return
            self.examine(" ".join(args))
            return

        if verb in ("inventory", "inv", "i"):
            self.show_inventory()
            return

        if verb == "map":
            self.show_map()
            return

        if verb == "save":
            filename = args[0] if args else "savegame.json"
            self.save(filename)
            return

        if verb == "load":
            filename = args[0] if args else "savegame.json"
            self.load(filename)
            return

        if verb == "help":
            self.show_help()
            return

        print("I don't understand that command. Type 'help'.")

    def describe_room(self):
        room = self.world.get_room(self.player.location)
        if not room:
            print("You are in an unknown place.")
            return

        print(f"\n{room.name}\n{room.description}")
        if room.details:
            print(room.details)

        if room.items:
            print("You see:", ", ".join(room.items))

        if room.npcs:
            visible_npcs = [self.world.npcs[npc_id].name for npc_id in room.npcs if self.world.npcs.get(npc_id)]
            if visible_npcs:
                print("People here:", ", ".join(visible_npcs))

        exits = room.visible_exits(self.state)
        if exits:
            print("Exits:", ", ".join(exits.keys()))

    def show_map(self):
        room = self.world.get_room(self.player.location)
        if not room:
            print("You have no idea where you are.")
            return
        exits = room.visible_exits(self.state)
        print(f"You are at {room.name}. Paths lead:", ", ".join(exits.keys()) if exits else "nowhere")

    def normalize_direction(self, direction):
        return self.DIRECTION_ALIASES.get(direction.lower(), direction.lower())

    def move(self, direction):
        direction = self.normalize_direction(direction)
        current_room = self.world.get_room(self.player.location)
        if not current_room:
            print("You can't move from here.")
            return

        exits = current_room.visible_exits(self.state)
        destination = exits.get(direction)
        if not destination:
            print("You can't go that way.")
            return

        self.player.location = destination
        self.describe_room()

    def take(self, item_name):
        item = self.world.find_item(item_name)
        room = self.world.get_room(self.player.location)
        if not item or item.id not in room.items:
            print("There's no", item_name, "here.")
            return

        room.items.remove(item.id)
        self.player.inventory.append(item.id)
        print(f"You take the {item.name}.")

    def drop(self, item_name):
        item = self.world.find_item(item_name)
        if not item or item.id not in self.player.inventory:
            print("You don't have", item_name)
            return

        self.player.inventory.remove(item.id)
        room = self.world.get_room(self.player.location)
        room.items.append(item.id)
        print(f"You drop the {item.name}.")

    def use(self, item_name):
        item = self.world.find_item(item_name)
        if not item or item.id not in self.player.inventory:
            print("You don't have", item_name)
            return

        location = self.player.location
        if item.id == "stick" and location == "forest_entrance":
            if self.state["mushroom_revealed"]:
                print("You already moved the brush and found the mushroom.")
                return
            self.world.rooms[location].items.append("mushroom")
            self.state["mushroom_revealed"] = True
            print("You use the stick to move the brush aside. A mushroom appears.")
            return

        if item.id == "lantern" and location == "deep_forest":
            if self.state["lantern_lit"]:
                print("The lantern already lights the path to the east.")
                return
            self.state["lantern_lit"] = True
            print("You light the lantern. A shadowy path to the east becomes visible.")
            return

        if item.id == "sword" and location == "hidden_grove":
            if self.state["chest_open"]:
                print("The chest is already open.")
                return
            self.state["chest_open"] = True
            self.world.rooms[location].items.append("gem")
            print("You pry the vines apart with the sword and open the chest. A glowing gem appears.")
            return

        print(f"You can't use the {item.name} here.")

    def talk(self, npc_name):
        npc = self.world.find_npc(npc_name)
        room = self.world.get_room(self.player.location)
        if not npc or npc.id not in room.npcs:
            print("There's no one here by that name.")
            return

        if npc.id == "old_woman":
            if "mushroom" in self.player.inventory and "lantern" not in self.player.inventory:
                self.player.inventory.remove("mushroom")
                self.player.inventory.append("lantern")
                print("The old woman takes the mushroom and hands you a lantern.")
                return
            print(npc.dialogue.get("default", npc.description))
            return

        if npc.id == "blacksmith":
            if "coal" in self.player.inventory and not self.state["pickaxe_obtained"]:
                self.player.inventory.remove("coal")
                self.player.inventory.append("pickaxe")
                self.state["pickaxe_obtained"] = True
                print("The blacksmith takes the coal and works the forge furiously.")
                print("After several minutes, he hands you a sturdy pickaxe.")
                return
            print(npc.dialogue.get("default", npc.description))
            return

        if npc.id == "miner":
            if "pickaxe" in self.player.inventory and not self.state["coal_from_miner"]:
                self.player.inventory.remove("pickaxe")
                self.player.inventory.append("coal")
                self.state["coal_from_miner"] = True
                print("The miner's face lights up.")
                print("'Finally! I'll dig deep now.' He disappears into the mine.")
                print("After a while, he returns with fresh coal dust on his clothes.")
                print("He hands you a chunk of coal: 'Here's what you wanted.'")
                return
            print(npc.dialogue.get("default", npc.description))
            return

        if npc.id == "scholar":
            if "gem" in self.player.inventory and not self.state["scholar_has_gem"]:
                self.player.inventory.remove("gem")
                self.state["scholar_has_gem"] = True
                print("The scholar's eyes widen. 'The gem! At last!'")
                print("He examines it carefully with a magnifying glass.")
                print("'With this, I can complete my research. You've done well, adventurer.'")
                print("He hands you the ancient book from his desk.")
                if "book" in self.world.rooms[self.player.location].items:
                    self.world.rooms[self.player.location].items.remove("book")
                self.player.inventory.append("book")
                return
            print(npc.dialogue.get("default", npc.description))
            return

        print(npc.description)

    def examine(self, target_name):
        room = self.world.get_room(self.player.location)
        if target_name.lower() in ("room", "here"):
            self.describe_room()
            return

        for npc_id in room.npcs:
            npc = self.world.npcs.get(npc_id)
            if npc and npc.matches(target_name):
                print(npc.description)
                return

        item = self.world.find_item(target_name)
        if item and (item.id in room.items or item.id in self.player.inventory):
            print(f"{item.name}: {item.description}")
            return

        print("You don't see that here.")

    def show_inventory(self):
        if not self.player.inventory:
            print("You carry nothing.")
            return
        items = [self.world.items[item_id].name for item_id in self.player.inventory]
        print("You carry:", ", ".join(items))

    def save(self, filename="savegame.json"):
        data = {
            "player": {
                "location": self.player.location,
                "inventory": self.player.inventory,
            },
            "world": self.world.serialize_state(),
            "state": self.state,
        }
        try:
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
            print(f"Saved to {filename}")
        except OSError as e:
            print("Failed to save:", e)

    def load(self, filename="savegame.json"):
        try:
            with open(filename) as f:
                data = json.load(f)
            self.player.location = data.get("player", {}).get("location", self.player.location)
            self.player.inventory = data.get("player", {}).get("inventory", self.player.inventory)
            self.world.restore_state(data.get("world", {}))
            self.state = data.get("state", self.state)
            print(f"Loaded from {filename}")
            self.describe_room()
        except (OSError, ValueError) as e:
            print("Failed to load:", e)

    def show_help(self):
        print("Available commands:")
        print("  look / l           - Inspect the current location")
        print("  go <direction>     - Move north, south, east, or west")
        print("  take <item>        - Pick up an object")
        print("  drop <item>        - Drop an item you carry")
        print("  use <item>         - Use an item from your inventory")
        print("  talk <person>      - Speak with someone in the room")
        print("  examine <thing>    - Inspect an item, person, or the room")
        print("  inventory / inv    - View your inventory")
        print("  map                - Show available exits")
        print("  save [file]        - Save your game state")
        print("  load [file]        - Load a saved game")
        print("  help               - Show this help text")
        print("  quit / exit        - Leave the game")
