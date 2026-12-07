# === Stage 12: Постраничный вывод ===
# Project: ThesisNotes
def paginate_sources(sources, page, per_page):
    if per_page <= 0:
        raise ValueError("Размер страницы должен быть больше нуля")
    if page < 0:
        raise ValueError("Номер страницы не может быть отрицательным")
    total_pages = (len(sources) + per_page - 1) // per_page
    if page >= total_pages:
        return [], 0, total_pages
    start = page * per_page
    end = start + per_page
    return sources[start:end], total_pages, len(sources)


def is_last_page(page, total_pages):
    return page >= total_pages


def is_first_page(page):
    return page == 0


def page_range(page, total_pages):
    if total_pages <= 1:
        return [0]
    start = max(0, page - 2)
    end = min(total_pages, page + 3)
    result = []
    if start > 0:
        result.append(0)
        if start > 1:
            result.append("...")
        for i in range(start, end):
            result.append(i)
    if end < total_pages:
        if end < total_pages - 1:
            result.append("...")
        result.append(total_pages - 1)
    return result
