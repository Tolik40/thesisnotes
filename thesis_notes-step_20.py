# === Stage 20: Общая сводка ===
# Project: ThesisNotes
from collections import Counter


def summarize_sources(sources):
    if not sources:
        return {"count": 0, "by_author": {}, "latest": []}

    by_author = Counter()
    latest = []
    for source in sources:
        by_author[source["author"]] += 1
        record = {
            "title": source["title"],
            "author": source["author"],
            "year": source["year"],
            "chapter": source["chapter"],
        }
        if latest or record["year"] > latest[0]["year"]:
            latest = [record] if not latest else [r for r in latest if r["year"] < record["year"]] + [record]

    return {
        "count": len(sources),
        "by_author": dict(by_author.most_common()),
        "latest": latest,
    }
