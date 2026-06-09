from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class Item:
    id: str
    name: str
    description: str
    portable: bool = True
    aliases: List[str] = field(default_factory=list)

    def matches(self, name: str) -> bool:
        normalized = name.strip().lower()
        if normalized == self.id or normalized == self.name.lower():
            return True
        return normalized in [alias.lower() for alias in self.aliases]


@dataclass
class NPC:
    id: str
    name: str
    description: str
    dialogue: Dict[str, str] = field(default_factory=dict)
    aliases: List[str] = field(default_factory=list)

    def matches(self, name: str) -> bool:
        normalized = name.strip().lower()
        if normalized == self.id or normalized == self.name.lower():
            return True
        return normalized in [alias.lower() for alias in self.aliases]


@dataclass
class Room:
    id: str
    name: str
    description: str
    details: str = ""
    exits: Dict[str, str] = field(default_factory=dict)
    items: List[str] = field(default_factory=list)
    npcs: List[str] = field(default_factory=list)

    def visible_exits(self, state: Dict[str, bool]) -> Dict[str, str]:
        visible = dict(self.exits)
        if self.id == "deep_forest" and not state.get("lantern_lit", False):
            visible.pop("east", None)
        return visible
