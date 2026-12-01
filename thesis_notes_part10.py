# === Stage 10: Текстовый поиск ===
# Project: ThesisNotes
import re


def highlight_matches(text, needles):
    """Подсвечивает вхождения needle в text, делая их заглавными.

    Поиск без учёта регистра. Возвращает строку с совпадениями,
    оформленными как \x1b[31m...<текст>\x1b[0m.
    """
    if not text:
        return ""

    needles = [n for n in needles if n]

    if not needles:
        return text

    # Собираем все совпадения с учётом позиции и максимальной длины,
    # чтобы перекрывающиеся вхождения не создавали конфликтов.
    matches = []
    for needle in needles:
        for match in re.finditer(re.escape(needle), text, re.IGNORECASE):
            matches.append((match.start(), match.end(), match.group()))

    if not matches:
        return text

    # Выбираем самые длинные совпадения — они приоритетнее.
    matches.sort(key=lambda m: (m[1] - m[0]), reverse=True)

    result = list(text)
    spans = []

    for start, end, _ in matches:
        # Пропускаем, если совпадение уже покрыто предыдущим.
        if spans and start < spans[-1][1]:
            continue
        spans.append((start, end))

    spans.sort()

    for index, (start, end) in enumerate(spans):
        prefix = text[start:end]
        highlighted = "\x1b[31m" + prefix.upper() + "\x1b[0m"
        result[start:end] = highlighted

    return "".join(result)


def format_source(source, needles=None):
    """Формирует строку вывода для источника с подсветкой полей.

    Поля: название, автор, год, глава. Подсветка применяется к
    текстовым полям (название, автор, глава) по переданным needle.
    """
    needles = needles or []

    title = source.get("title", "")
    author = source.get("author", "")
    year = source.get("year", "")
    chapter = source.get("chapter", "")

    lines = []

    if title:
        lines.append(highlight_matches(title, needles))

    if author:
        lines.append(highlight_matches(author, needles))

    if year:
        lines.append("Год: " + year)

    if chapter:
        lines.append("Глава: " + highlight_matches(chapter, needles))

    return "\n".join(lines)


if __name__ == "__main__":
    sample = {
        "title": "Методы исследования в философии науки",
        "author": "Иванов Петр",
        "year": "2021",
        "chapter": "Глава 3",
    }

    print(format_source(sample, ["исследовани", "ivanov"]))
