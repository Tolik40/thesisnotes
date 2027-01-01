# === Stage 23: Серии по дням ===
# Project: ThesisNotes
import calendar
from collections import Counter


def _normalize_date(value):
    if isinstance(value, tuple):
        year, month, day = value
    elif isinstance(value, (list,)):
        year, month, day = value[0], value[1], value[2]
    else:
        year, month, day = value.year, value.month, value.day
    return date(year, month, day)


def _group_by_date(actions):
    grouped = Counter()
    for action in actions:
        if hasattr(action, "date"):
            grouped[_normalize_date(action.date)] += 1
        elif hasattr(action, "action_date"):
            grouped[_normalize_date(action.action_date)] += 1
        elif isinstance(action, dict) and "date" in action:
            grouped[_normalize_date(action["date"])] += 1
        elif isinstance(action, dict) and "action_date" in action:
            grouped[_normalize_date(action["action_date"])] += 1
        else:
            raise ValueError("Действие не содержит поля даты")
    return grouped


def _build_streaks(grouped):
    streaks = []
    for day in sorted(grouped):
        count = grouped[day]
        if count > 0:
            streaks.append((day, count))
    return streaks


def calculate_streaks(actions):
    grouped = _group_by_date(actions)
    streaks = _build_streaks(grouped)
    return streaks


def max_streak(actions):
    return max((count for _, count in calculate_streaks(actions)), default=0)


def total_actions(actions):
    return sum(count for _, count in calculate_streaks(actions))


if __name__ == "__main__":
    from datetime import date

    sample_actions = [
        {"date": date(2024, 1, 1), "action": "добавлен_источник"},
        {"date": date(2024, 1, 2), "action": "добавлена_цитата"},
        {"date": date(2024, 1, 3), "action": "изменена_глава"},
        {"date": date(2024, 1, 4), "action": "добавлен_источник"},
        {"date": date(2024, 1, 10), "action": "добавлена_цитата"},
    ]

    streaks = calculate_streaks(sample_actions)
    for start, count in streaks:
        print(f"{start} - {count} действий")
    print(f"Максимальная серия: {max_streak(sample_actions)} дней")
    print(f"Всего действий: {total_actions(sample_actions)}")
