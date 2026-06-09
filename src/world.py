from .model import Item, NPC, Room


class World:
    def __init__(self):
        self.rooms = self._build_rooms()
        self.items = self._build_items()
        self.npcs = self._build_npcs()

    def _build_items(self):
        return {
            "coin": Item(
                id="coin",
                name="Coin",
                description="A dull copper coin from the marketplace.",
                aliases=["copper coin"],
            ),
            "stick": Item(
                id="stick",
                name="Stick",
                description="A sturdy wooden stick, useful for poking around.",
                aliases=["branch"],
            ),
            "sword": Item(
                id="sword",
                name="Sword",
                description="A rusty sword with a keen edge. It feels balanced in your hand.",
            ),
            "mushroom": Item(
                id="mushroom",
                name="Mushroom",
                description="A bright red mushroom with white spots. It smells faintly sweet.",
            ),
            "lantern": Item(
                id="lantern",
                name="Lantern",
                description="An old lantern with enough oil for one evening.",
            ),
            "gem": Item(
                id="gem",
                name="Gem",
                description="A small glowing gem hidden inside a wooden chest.",
                aliases=["jewel"],
            ),
        }

    def _build_npcs(self):
        return {
            "old_woman": NPC(
                id="old_woman",
                name="Old Woman",
                description="A kind-eyed villager who knows the forest well.",
                aliases=["woman", "villager"],
                dialogue={
                    "default": "The old woman says, 'If you go north, use something bright in the deep forest.'",
                    "mushroom": "She takes the mushroom and offers you a lantern in return.",
                },
            ),
        }

    def _build_rooms(self):
        return {
            "village_square": Room(
                id="village_square",
                name="Village Square",
                description="A quiet square with a bubbling fountain and a path to the north.",
                details="A faded sign reads: 'Beware the deep forest'.",
                exits={"north": "forest_entrance"},
                items=["coin"],
                npcs=["old_woman"],
            ),
            "forest_entrance": Room(
                id="forest_entrance",
                name="Forest Entrance",
                description="Tall trees create a green tunnel. A narrow path leads deeper north.",
                details="The ivy is thick, and you can see something red in the underbrush.",
                exits={"south": "village_square", "north": "deep_forest"},
                items=["stick"],
            ),
            "deep_forest": Room(
                id="deep_forest",
                name="Deep Forest",
                description="The forest grows dark and quiet. A faint trail leads east into shadow.",
                details="The air is cooler here, and there is a strange glow farther east.",
                exits={"south": "forest_entrance", "east": "hidden_grove"},
                items=["sword"],
            ),
            "hidden_grove": Room(
                id="hidden_grove",
                name="Hidden Grove",
                description="A secret grove bathed in soft moonlight. A wooden chest rests on a stone plinth.",
                details="The chest is locked by vines. Perhaps something sharp will open it.",
                exits={"west": "deep_forest"},
                items=[],
            ),
        }

    def find_item(self, name: str):
        for item in self.items.values():
            if item.matches(name):
                return item
        return None

    def find_npc(self, name: str):
        for npc in self.npcs.values():
            if npc.matches(name):
                return npc
        return None

    def get_room(self, room_id: str):
        return self.rooms.get(room_id)

    def serialize_state(self):
        return {room_id: {"items": room.items[:]} for room_id, room in self.rooms.items()}

    def restore_state(self, state):
        for room_id, room_data in state.items():
            room = self.rooms.get(room_id)
            if room:
                room.items = room_data.get("items", [])[:]
