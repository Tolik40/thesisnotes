# === Stage 15: Массовое обновление ===
# Project: ThesisNotes
from datetime import datetime


class ThesisNotes:
    SOURCES = []
    QUOTES = []

    def __init__(self, sources=None, quotes=None):
        self.sources = sources if sources is not None else []
        self.quotes = quotes if quotes is not None else []

    def preview(self, field, value, source_ids):
        changes = []
        for source_id in source_ids:
            source = self._find_source(source_id)
            if source is None:
                changes.append({'id': source_id, 'action': 'unknown'})
                continue
            current = getattr(source, field)
            if current != value:
                changes.append({
                    'id': source['id'],
                    'field': field,
                    'old': current,
                    'new': value,
                })
        return changes

    def apply(self, field, value, source_ids):
        for change in self.preview(field, value, source_ids):
            if change['action'] == 'unknown':
                continue
            source = self._find_source(change['id'])
            if source is not None:
                setattr(source, field, value)
        return len(self.preview(field, value, source_ids)) == 0

    def _find_source(self, source_id):
        for source in self.sources:
            if source['id'] == source_id:
                return source
        return None


def main():
    notes = ThesisNotes()
    notes.sources = [
        {'id': 1, 'title': 'Иванов', 'author': 'Иванов И.И.', 'year': 2018, 'chapter': 3},
        {'id': 2, 'title': 'Петров', 'author': 'Петров П.П.', 'year': 2019, 'chapter': 4},
        {'id': 3, 'title': 'Сидоров', 'author': 'Сидоров С.С.', 'year': 2020, 'chapter': 5},
    ]

    selected = [1, 2]
    field = 'year'
    new_value = 2021
    changes = notes.preview(field, new_value, selected)

    print('Preview of changes:')
    for change in changes:
        print(change)

    affected = [s['id'] for s in notes.sources if s['id'] in selected]
    print('Affected source ids:', affected)

    applied = notes.apply(field, new_value, selected)
    print('Number of applied changes:', applied)

    for source in notes.sources:
        print(source)


if __name__ == '__main__':
    main()
