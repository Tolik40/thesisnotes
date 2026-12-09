# === Stage 13: Быстрые фильтры ===
# Project: ThesisNotes
import datetime

TODAY = datetime.date.today()


def _parse_date(value):
    if not value:
        return None
    try:
        return datetime.date.fromisoformat(value.strip())
    except (ValueError, AttributeError):
        return None


def is_today(record):
    due = _parse_date(record.get("due_date"))
    if due is None:
        return False
    return due.isoformat() == TODAY.isoformat()


def is_this_week(record):
    due = _parse_date(record.get("due_date"))
    if due is None:
        return False
    return due >= TODAY - datetime.timedelta(days=6)


def is_overdue(record):
    due = _parse_date(record.get("due_date"))
    if due is None:
        return False
    return due < TODAY


def classify(record):
    if is_overdue(record):
        return "overdue"
    if is_today(record):
        return "today"
    if is_this_week(record):
        return "this_week"
    return "later"


def filter_by_status(records, status):
    return [r for r in records if classify(r) == status]


def apply_quick_filters(records):
    return {
        "today": filter_by_status(records, "today"),
        "this_week": filter_by_status(records, "this_week"),
        "overdue": filter_by_status(records, "overdue"),
    }
