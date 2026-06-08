class World:
    def __init__(self):
        # Simple example world with three connected rooms
        self.rooms = {
            "village_square": {
                "name": "Village Square",
                "desc": "A small square with a fountain and a path to the north.",
                "items": ["coin"],
                "exits": {"north": "forest_entrance"}
            },
            "forest_entrance": {
                "name": "Forest Entrance",
                "desc": "Tall trees block the sky. A dark path leads north.",
                "items": ["stick"],
                "exits": {"south": "village_square", "north": "deep_forest"}
            },
            "deep_forest": {
                "name": "Deep Forest",
                "desc": "The forest grows dark and quiet. You see a glint on the ground.",
                "items": ["sword"],
                "exits": {"south": "forest_entrance"}
            }
        }
