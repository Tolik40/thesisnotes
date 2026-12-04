# === Stage 11: Группировка ===
# Project: ThesisNotes
from collections import Counter, defaultdict


def group_sources_by_author(sources):
    counts = Counter(source["author"] for source in sources)
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def group_sources_by_author_sorted(sources):
    grouped = defaultdict(list)
    for source in sources:
        grouped[source["author"]].append(source)
    return {author: sorted(entries, key=lambda item: item["title"]) for author, entries in sorted(grouped.items())}


def summarize_sources(sources):
    total = len(sources)
    by_author = group_sources_by_author(sources)
    by_author_sorted = group_sources_by_author_sorted(sources)
    return {
        "total": total,
        "by_author": by_author,
        "by_author_sorted": by_author_sorted,
    }


if __name__ == "__main__":
    sample = [
        {"title": "Методология", "author": "Иванов", "year": 2019, "chapter": 1},
        {"title": "Результаты", "author": "Иванов", "year": 2020, "chapter": 2},
        {"title": "Анализ", "author": "Петров", "year": 2018, "chapter": 3},
        {"title": "Обзор", "author": "Иванов", "year": 2021, "chapter": 4},
    ]
    print(summarize_sources(sample))
