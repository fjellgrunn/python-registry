"""Dispatch a read by the ordered coordinate of its key."""

from fjell_core import Reader
from fjell_types import Item, Key, check, kind
from fjell_validation import validate_result


class Registry:
    """Dispatch by the whole type path, not just the leaf type."""

    def __init__(self) -> None:
        self._readers: dict[tuple[str, ...], Reader] = {}

    def register(self, coordinate: tuple[str, ...], reader: Reader) -> None:
        check(
            type(coordinate) is tuple
            and 1 <= len(coordinate) <= 6
            and coordinate not in self._readers,
            "duplicate or invalid coordinate",
        )
        for kt in coordinate:
            kind(kt)
        self._readers[coordinate] = reader

    def get(self, key: Key) -> Item | None:
        coordinate = (key.kt, *(x.kt for x in key.loc))
        check(coordinate in self._readers, "unknown coordinate")
        item = self._readers[coordinate].get(key)
        validate_result(key, item)
        return item
