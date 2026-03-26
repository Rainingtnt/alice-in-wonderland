import re
from collections import Counter

BASIC_STOPWORDS = {
    # articles & conjunctions
    "the", "or", "but", "an", "a", "and", "although", "because", "since",

    # prepositions
    "in", "on", "at", "to", "of", "for", "with", "by", "as", "into", "about", "over",

    # pronouns
    "i", "you", "we", "he", "she", "they", "it", "them", "their", "his", "her", "your",

    # common verbs
    "is", "are", "was", "were", "be", "been", "have", "has", "had", "do", "does", "did",

    # misc
    "this", "that", "there", "then", "what", "when", "which", "who", "so", "if", "not", "all"
}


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
    if p.lower().startswith("chapter"):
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

    words = extract_words(cleaned)
    words = [w for w in words if w not in BASIC_STOPWORDS]
    freq = Counter(words)

    scored = []
    for p in paragraphs:
        p_words = extract_words(p)
        p_words = [w for w in p_words if w not in BASIC_STOPWORDS]

        if not p_words:
            continue

        score = sum(freq[w] for w in p_words)
        scored.append((score, p))

    top = sorted(scored, reverse=True)[:2]
    summary = "\n\n".join(p for _, p in top)

    return summary
