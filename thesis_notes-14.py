# === Stage 14: Поиск дубликатов ===
# Project: ThesisNotes
import re

def normalize_text(value):
    if value is None:
        return ""
    text = str(value)
    text = re.sub(r"\s+", " ", text)
    text = text.strip().lower()
    return text


def normalize_author(value):
    if value is None:
        return ""
    author = str(value)
    author = re.sub(r"\s+", " ", author).strip().lower()
    parts = author.split(" ")
    if len(parts) >= 2:
        initial, rest = parts[0], " ".join(parts[1:])
        rest_parts = rest.split(" ")
        if rest_parts and re.fullmatch(r"[а-яё]+", rest_parts[-1]):
            rest_parts = rest_parts[:-1]
            author = initial + " " + " ".join(rest_parts)
    return author


def normalize_title(value):
    if value is None:
        return ""
    title = str(value)
    title = re.sub(r"\s+", " ", title).strip().lower()
    title = re.sub(r"[^a-zа-яё0-9\s]", " ", title)
    title = re.sub(r"\s+", " ", title).strip()
    return title


def normalize_year(value):
    if value is None:
        return ""
    match = re.search(r"(\d{4})", str(value))
    return match.group(1) if match else ""


def normalize_source(source):
    return {
        "title": normalize_title(source.get("title")),
        "author": normalize_author(source.get("author")),
        "year": normalize_year(source.get("year")),
        "chapter": normalize_text(source.get("chapter")),
    }


def source_signature(source):
    normalized = normalize_source(source)
    return (
        normalized["author"],
        normalized["title"],
        normalized["year"],
        normalized["chapter"],
    )


def find_duplicate_sources(sources):
    signatures = {}
    for source in sources:
        signature = source_signature(source)
        if signature not in signatures:
            signatures[signature] = []
        signatures[signature].append(source)
    duplicates = [
        group
        for group in signatures.values()
        if len(group) > 1
    ]
    return duplicates
