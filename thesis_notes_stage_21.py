# === Stage 21: Недельный отчёт ===
# Project: ThesisNotes
def generate_week_report(sources, quotes):
    """
    Недельный отчёт: источники и цитаты в виде текстовой таблицы.
    `sources` — список объектов/словарей с полями:
        название, автор, год, глава, добавлена (дата в 'YYYY-MM-DD')
    `quotes` — список объектов/словарей с полями:
        текст, источник (ссылка на источник или его ключ), добавлена (дата)
    Возвращает строку отчёта.
    """
    line = "=" * 70
    header = "НЕДЕЛЬНЫЙ ОТЧЁТ: ИСТОЧНИКИ И ЦИТАТЫ"
    report = [line, header.center(70), line]

    # --- Источники ---
    report.append("")
    report.append("ИСТОЧНИКИ")
    report.append("-" * 70)
    if not sources:
        report.append("  (нет источников)")
    else:
        report.append(f"{'№':<3} {'Глава':<7} {'Автор':<20} {'Год':<6} {'Название':<25} {'Добавлена'}")
        report.append("-" * 70)
        for i, src in enumerate(sources, start=1):
            if isinstance(src, dict):
                name = src.get("название", "")
                author = src.get("автор", "")
                year = src.get("год", "")
                chapter = src.get("глава", "")
                added = src.get("добавлена", "")
            else:
                name = getattr(src, "название", "")
                author = getattr(src, "автор", "")
                year = getattr(src, "год", "")
                chapter = getattr(src, "глава", "")
                added = getattr(src, "добавлена", "")
            report.append(f"{i:<3} {str(chapter):<7} {str(author):<20} {str(year):<6} {name:<25} {added}")

    # --- Цитаты ---
    report.append("")
    report.append("ЦИТАТЫ")
    report.append("-" * 70)
    if not quotes:
        report.append("  (нет цитат)")
    else:
        report.append(f"{'№':<3} {'Источник':<20} {'Текст':<40} {'Добавлена'}")
        report.append("-" * 70)
        for i, q in enumerate(quotes, start=1):
            if isinstance(q, dict):
                src_key = q.get("источник", "")
                text = q.get("текст", "")
                added = q.get("добавлена", "")
            else:
                src_key = getattr(q, "источник", "")
                text = getattr(q, "текст", "")
                added = getattr(q, "добавлена", "")
            report.append(f"{i:<3} {str(src_key):<20} {text:<40} {added}")

    report
