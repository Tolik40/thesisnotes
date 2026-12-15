# === Stage 16: Избранное ===
# Project: ThesisNotes
from __future__ import annotations

__all__ = ["is_favorite", "favorite_sources", "toggle_favorite"]


class Source:
    def __init__(self, title: str, author: str, year: int, chapter: int) -> None:
        self.title = title
        self.author = author
        self.year = year
        self.chapter = chapter
        self._favorite = False

    def is_favorite(self) -> bool:
        return self._favorite

    def toggle_favorite(self) -> None:
        self._favorite = not self._favorite


def is_favorite(source: Source) -> bool:
    return source.is_favorite()


def favorite_sources(sources: list[Source]) -> list[Source]:
    return [s for s in sources if s.is_favorite()]


def toggle_favorite(source: Source) -> bool:
    if not isinstance(source, Source):
        raise TypeError("source должен быть объектом Source")
    source.toggle_favorite()
    return source.is_favorite()
