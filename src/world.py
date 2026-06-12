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
            "coal": Item(
                id="coal",
                name="Coal",
                description="Dark and sooty coal, freshly mined from the deep earth.",
                aliases=["lump of coal"],
            ),
            "pickaxe": Item(
                id="pickaxe",
                name="Pickaxe",
                description="A heavy pickaxe with a sharp steel head.",
                aliases=["pick", "axe"],
            ),
            "book": Item(
                id="book",
                name="Ancient Book",
                description="A leather-bound tome with mysterious runes on the cover.",
                aliases=["tome", "ancient tome"],
            ),
            "key": Item(
                id="key",
                name="Rusty Key",
                description="An old key that looks like it unlocks something important.",
                aliases=["rusty key", "golden key"],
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
            "blacksmith": NPC(
                id="blacksmith",
                name="Blacksmith",
                description="A burly blacksmith with soot-covered hands and a keen eye.",
                aliases=["smith"],
                dialogue={
                    "default": "The blacksmith says, 'I could forge a fine pickaxe if you bring me coal from the mine.'",
                    "coal": "The blacksmith takes the coal and works the forge. A sturdy pickaxe emerges!",
                },
            ),
            "miner": NPC(
                id="miner",
                name="Miner",
                description="A weathered miner with coal dust in his beard and tired eyes.",
                aliases=["worker"],
                dialogue={
                    "default": "The miner says, 'I could dig for coal if I had a proper pickaxe. Right now my old tools are worn out.'",
                    "pickaxe": "The miner's eyes light up. 'Finally! I'll get that coal for you right away!'",
                },
            ),
            "scholar": NPC(
                id="scholar",
                name="Scholar",
                description="An elderly scholar in a dusty tower, surrounded by books and scrolls.",
                aliases=["wizard", "mage", "old man"],
                dialogue={
                    "default": "The scholar says, 'The gem holds ancient power. Bring it to me, and I can unlock greater mysteries.'",
                    "gem": "The scholar examines the gem closely. 'Remarkable! With this, I can complete my research.'",
                },
            ),
        }

    def _build_rooms(self):
        return {
            "village_square": Room(
                id="village_square",
                name="Village Square",
                description="A quiet square with a bubbling fountain and paths in multiple directions.",
                details="A faded sign reads: 'Beware the deep forest'. Another sign points east: 'Smithy'.",
                exits={"north": "forest_entrance", "east": "blacksmith_shop"},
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
            "blacksmith_shop": Room(
                id="blacksmith_shop",
                name="Blacksmith's Shop",
                description="A roaring forge fills this workshop with heat and light. Weapons and tools line the walls.",
                details="The blacksmith looks up from his work. A sign says: 'Coal wanted. Pickaxe offered.'",
                exits={"west": "village_square", "east": "mine_entrance"},
                items=[],
                npcs=["blacksmith"],
            ),
            "mine_entrance": Room(
                id="mine_entrance",
                name="Mine Entrance",
                description="The mouth of a dark mine yawns before you. A weathered miner stands nearby.",
                details="The entrance is fortified with wooden beams. You can hear faint echoing from within.",
                exits={"west": "blacksmith_shop", "east": "mine_interior"},
                items=[],
                npcs=["miner"],
            ),
            "mine_interior": Room(
                id="mine_interior",
                name="Mine Interior",
                description="Deep underground, the air is thick with dust. A vein of coal glimmers in the torchlight.",
                details="The walls are rough stone, and you can see evidence of recent mining.",
                exits={"west": "mine_entrance", "north": "tower_base"},
                items=["coal"],
            ),
            "tower_base": Room(
                id="tower_base",
                name="Tower Base",
                description="A tall stone tower rises before you, covered in ivy and ancient runes.",
                details="A heavy wooden door is carved with strange symbols. It feels old, very old.",
                exits={"south": "mine_interior", "north": "tower_interior"},
                items=["key"],
            ),
            "tower_interior": Room(
                id="tower_interior",
                name="Tower Study",
                description="Inside the tower, a circular room is lined with shelves of ancient books and magical instruments.",
                details="The scholar sits at a wooden desk, studying a dusty tome. Moonlight streams through a high window.",
                exits={"south": "tower_base"},
                items=["book"],
                npcs=["scholar"],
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
