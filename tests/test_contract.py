from pathlib import Path

import pytest
from fjell_types import Invalid, Item, Key, loads

from fjell_registry import Registry

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


class Fixed:
    def __init__(self, item):
        self.item = item

    def get(self, key):
        return self.item


COORD = ("entry", "statement", "account")


def test_dispatch():
    reg = Registry()
    reg.register(COORD, Fixed(ENTRY))
    other = Key("report", 1).child("entry", 0)
    another = Item({**ENTRY.to_dict(), "key": other.to_dict()})
    reg.register(("entry", "report"), Fixed(another))
    reg.register(("account",), Fixed(None))
    assert reg.get(ITEMS[0].key) is None
    assert reg.get(other) == another
    assert reg.get(ENTRY.key) == ENTRY
    for coord in [(), COORD, ("!",)]:
        with pytest.raises(Invalid):
            reg.register(coord, Fixed(None))
    assert reg.get(ENTRY.key) == ENTRY


def test_bad_coordinate_and_owner():
    reg = Registry()
    with pytest.raises(Invalid):
        reg.get(ENTRY.key)
    reg.register(COORD, Fixed(ENTRY))
    foreign = Key("account", "acct-8").child("statement", "2026-11").child("entry", 0)
    with pytest.raises(Invalid):
        reg.get(foreign)
