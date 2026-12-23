# === Stage 19: Просмотр истории ===
# Project: ThesisNotes
def source_history_compact(record):
    """Компактный вид истории одной записи «источник»."""
    lines = []
    lines.append("=== Источник: {}".format(record.get("title", "<без названия>")))
    lines.append("Автор: {}".format(record.get("author", "<не указан>")))
    lines.append("Год: {}".format(record.get("year", "<не указан>")))
    lines.append("Глава: {}".format(record.get("chapter", "<не указана>")))
    lines.append("--- История изменений ({}) ---".format(len(record.get("history", []))))
    for entry in record.get("history", []):
        lines.append("[{}] {} — {}".format(entry.get("date"), entry.get("action"), entry.get("note", "")))
    return "\n".join(lines)


def render_source_history_compact(record, width=80):
    """Формирует компактный отчёт и выводит его."""
    text = source_history_compact(record)
    print(text)
    print("")
    lines = text.splitlines()
    for line in lines:
        if len(line) > width:
            print(line[:width - 3] + "...")
    return text


def summarize_source_history(record):
    """Краткое резюме по истории записи «источник»."""
    history = record.get("history", [])
    actions = [entry.get("action", "") for entry in history if entry.get("action")]
    if not actions:
        return "История пуста."
    most_common = max(set(actions), key=actions.count)
    return "Запись изменялась {} раз. Наиболее частое действие: «{}».".format(
        len(history), most_common
    )


def build_source_history_compact(record):
    """Собирает финальный компактный вид истории."""
    summary = summarize_source_history(record)
    output = [summary]
    output.append(source_history_compact(record))
    return "\n".join(output)
