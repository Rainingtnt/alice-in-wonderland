import re
from collections import Counter


def cut_into_paragraphs(text):
    parts = re.split(r"\n\s*\n", text)
    return [p.strip() for p in parts if p.strip()]


def extract_words(text):
    return re.findall(r"[a-zA-Z]+", text.lower())


def paragraph_ok(p):
    if len(p) < 150:
        return False
    if len(p.split()) < 30:
        return False
    return True


def summarize(id_book):
    from bookworm import read_book, clean_header_footer

    raw = read_book(id_book)
    cleaned = clean_header_footer(raw)

    paragraphs = cut_into_paragraphs(cleaned)
    paragraphs = [p for p in paragraphs if paragraph_ok(p)]

    if not paragraphs:
        return "Résumé indisponible."

    return paragraphs[0]
