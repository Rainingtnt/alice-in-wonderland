import argparse
import requests
import spacy
from collections import Counter

parser = argparse.ArgumentParser(prog="Bookworm", description="Ce programme permet de lire et utiliser un modele d'ia selon ce que vous voulez.")
parser.add_argument("--lexdiv", nargs=1, type=int, help="Cette commende permet de mesurer la richesse vocabulaire d'un livre.")
parser.add_argument("--clean", nargs=1, type=int, help="Nettoie un livre et affiche un extrait.")
parser.add_argument("--entities", nargs=1, type=int, help="Affiche les entités nommées du livre.")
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

if args.clean:
    book_id = args.clean[0]
    text = read_book(book_id)
    cleaned = clean_header_footer(text)
    print(cleaned[:500])

if args.entities:
    book_id = args.entities[0]
    result = entities(book_id)
    print(result)
