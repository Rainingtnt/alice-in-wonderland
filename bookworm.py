import argparse
import requests
import spacy
from collections import Counter

parser = argparse.ArgumentParser(prog="Bookworm", description="Ce programme permet de lire et utiliser un modele d'ia selon ce que vous voulez.")
parser.add_argument("--lexdiv", nargs=1, type=int, help="Cette commende permet de mesurer la richesse vocabulaire d'un livre.")
parser.add_argument("--clean", nargs=1, type=int, help="Nettoie un livre et affiche un extrait.")
parser.add_argument("--entities", nargs=1, type=int, help="Affiche les entités nommées du livre.")
parser.add_argument("--topics", nargs=1, type=int, help="Affiche les mots-clés du livre.")
parser.add_argument("--summarize", nargs=1, type=int, help="Affiche un résumé du livre.")
args = parser.parse_args()

def read_book(book_id):
    url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception("Livre Introuvable")
    return response.text

def clean_header_footer(text):
    head = text.find("*** START")
    footer = text.find("*** END")
    if head == -1 or footer == -1:
        return text
    return text[head:footer]

def topics(id_book):
    book_text = read_book(id_book)
    text_cleaned = clean_header_footer(book_text)
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text_cleaned[:10000])
    keywords = [
        token.lemma_.lower()
        for token in doc
        if token.is_alpha and not token.is_stop
    ]
    most_common = [word for word, count in Counter(keywords).most_common(10)]
    return most_common

def entities(id_book):
    text = read_book(id_book)
    cleaned = clean_header_footer(text)
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(cleaned[:20000]) # the speed limit of spacy is bad, so we limit the text to 20k characters
    persons = []
    locations = []
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            persons.append(ent.text)
        if ent.label_ in ("GPE", "LOC"):
            locations.append(ent.text)
    return {
        "characters": Counter(persons).most_common(10),
        "locations": Counter(locations).most_common(10)
    }


def lexdiv(id_book):

    book_text = read_book(id_book)
    text_cleaned = clean_header_footer(book_text)

    nlp = spacy.load("en_core_web_sm")

    doc = nlp(text_cleaned)

    genre_keywords = {
        "Fantasy": [
            "dragon", "wizard", "magic", "sword", "kingdom", "quest", "elf", "dwarf",
            "spell", "enchant", "sorcerer", "prophecy", "dungeon", "throne", "goblin",
            "potion", "rune", "mythical", "realm", "castle"
        ],
        "Science-Fiction": [
            "spaceship", "robot", "alien", "planet", "galaxy", "laser", "cyborg",
            "android", "warp", "quantum", "starship", "clone", "radiation", "satellite",
            "astronaut", "cosmos", "nebula", "teleport", "artificial", "spacecraft"
        ],
        "Romance": [
            "love", "heart", "kiss", "passion", "romance", "darling", "embrace",
            "tenderness", "longing", "affection", "desire", "beloved", "adore",
            "devotion", "admire", "charming", "wedding", "marriage", "gentle", "sigh"
        ],
        "Mystery/Thriller": [
            "murder", "detective", "clue", "suspect", "crime", "investigation", "alibi",
            "witness", "poison", "corpse", "inspector", "mystery", "evidence", "guilty",
            "chase", "threat", "secret", "conspiracy", "blackmail", "trap"
        ],
        "Horror": [
            "blood", "darkness", "ghost", "haunted", "scream", "death", "monster",
            "curse", "shadow", "terror", "nightmare", "grave", "demon", "skull",
            "creep", "evil", "sinister", "dread", "corpse", "shriek"
        ],
        "Adventure": [
            "journey", "explore", "treasure", "island", "escape", "danger", "expedition",
            "wilderness", "survival", "pirate", "captain", "voyage", "discover", "hunt",
            "trail", "brave", "hero", "climb", "river", "storm"
        ],
        "Historical": [
            "king", "queen", "century", "empire", "revolution", "ancient", "medieval",
            "knight", "cathedral", "soldier", "dynasty", "conquest", "throne", "lord",
            "peasant", "nobleman", "chariot", "battle", "siege", "feudal"
        ],
        "Young Adult": [
            "teenager", "highschool", "crush", "bully", "prom", "college", "rebel",
            "identity", "friendship", "heartbreak", "drama", "clique", "popularity",
            "coming", "age", "awkward", "hormone", "misfit", "peer", "pressure"
        ],
        "Kids": [
            "puppy", "fairy", "princess", "toy", "playground", "candy", "unicorn",
            "mommy", "daddy", "bedtime", "cartoon", "superhero", "giggle", "cuddle",
            "rainbow", "cookie", "bunny", "monster", "wish", "birthday"
        ],
    }

    tokens = [token.text.lower() for token in doc if token.is_alpha]
    unique_tokens = set(tokens)
    ttr = len(unique_tokens) / len(tokens) if tokens else 0

    lemmas = set(
        token.lemma_.lower()
        for token in doc
        if token.is_alpha and not token.is_stop
    )

    genre_scores = {}
    for genre, keywords in genre_keywords.items():
        matches = [kw for kw in keywords if kw in lemmas]
        genre_scores[genre] = (len(matches), matches)

    ranked_genres = sorted(genre_scores.items(), key=lambda x: x[1][0], reverse=True)
    best_genre = ranked_genres[0][0]

    return best_genre


if args.clean:
    book_id = args.clean[0]
    text = read_book(book_id)
    cleaned = clean_header_footer(text)
    print(cleaned[:500])

if args.entities:
    book_id = args.entities[0]
    result = entities(book_id)
    print(result)

if args.lexdiv:
    book_id = args.lexdiv[0]
    genre = lexdiv(book_id)
    print(genre)

if args.topics:
    book_id = args.topics[0]
    keywords = topics(book_id)
    print(keywords)
    
if args.summarize:
    from summarizer import summarize
    book_id = args.summarize[0]
    print(summarize(book_id))
