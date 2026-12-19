from __future__ import annotations

from typing import Any


class EnumLookup:
    """Resolve members in the enum table parsed by PyREUser3."""

    def __init__(self, data: dict[str, dict[str, int]]) -> None:
        self._data = data

    def value(self, enum_type: str, member: str) -> int:
        try:
            return self._data[enum_type][member]
        except KeyError as exc:
            raise KeyError(f"enum member not found: {enum_type}.{member}") from exc


def enum_int(value: Any) -> int | None:
    """Return an int from raw ints or PyREUser3 labels like '[5] PC'."""

    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        text = value.strip()
        if text.startswith("[") and "]" in text:
            number_text = text[1 : text.index("]")]
            try:
                return int(number_text, 0)
            except ValueError:
                return None
        try:
            return int(text, 0)
        except ValueError:
            return None
    return None
