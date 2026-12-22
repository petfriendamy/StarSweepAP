from typing import NamedTuple, Optional
from BaseClasses import Location, Item, ItemClassification

class StarSweepLocation(Location):
    game = "StarSweep"

class StarSweepItem(Item):
    game = "StarSweep"

class ItemData(NamedTuple):
    ap_code: Optional[int]
    classification: ItemClassification
    count: Optional[int] = 1

class LocData(NamedTuple):
    ap_code: Optional[int]
    region: Optional[str]
