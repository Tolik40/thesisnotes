# === Stage 18: История изменений ===
# Project: ThesisNotes
class SourceChange:
    def __init__(self, field, old_value, new_value, timestamp):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.timestamp = timestamp

    def as_record(self):
        return {
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "timestamp": self.timestamp,
        }


class Source:
    def __init__(self, title, author, year, chapter):
        self.title = title
        self.author = author
        self.year = year
        self.chapter = chapter
        self._changes = []

    def _record(self, field, old_value, new_value, timestamp=None):
        timestamp = timestamp or datetime.now().isoformat()
        self._changes.append(SourceChange(field, old_value, new_value, timestamp))
        setattr(self, field, new_value)

    def add_change(self, field, new_value, timestamp=None):
        old_value = getattr(self, field)
        self._record(field, old_value, new_value, timestamp)

    def revert(self, field, value, timestamp=None):
        old_value = getattr(self, field)
        self._record(field, old_value, value, timestamp)
        setattr(self, field, old_value)

    def get_changes(self):
        return list(self._changes)

    def summary(self):
        lines = []
        for change in self._changes:
            lines.append(
                f"{change.timestamp} — {change.field}: "
                f"{change.old_value} -> {change.new_value}"
            )
        return "\n".join(lines)

    def count(self):
        return len(self._changes)
