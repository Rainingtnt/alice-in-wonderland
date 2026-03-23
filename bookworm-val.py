import argparse
import requests
import spacy
from collections import Counter

parser = argparse.ArgumentParser(prog="Bookworm", description="Ce programme permet de lire et utiliser un modele d'ia selon e que vous voulez. Voici les commandes disponibles :")
parser.add_argument("--lexdiv", nargs=1, type=int, help="Cette commende permet de mesurer la richeese vocabulaire d'un livre.")
parser.add_argument("--clean", nargs=1, type=int, help="Nettoie un livre et affiche un extrait.")
args = parser.parse_args()
print(args.lexdiv)

def read_book(book_id):
    url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception("Livre Introuvable")
    return response.text

def clean_header_footer(text):
    head = text.find("*** START OF")
    footer = text.find("*** END OF")
    
    if head == -1 or footer == -1:
        return text
    return text[head:footer]


def topics(id_book):

    book_text = read_book(id_book)
    text_cleaned = clean_header_footer(book_text)

    nlp = spacy.load("en_core_news_sm")

    doc = nlp(text_cleaned[:10000])

    keywords = [
        token.lemma_.lower()
        for token in doc
        if token.is_alpha and not token.is_stop
    ]

    most_common = [word for word, count in Counter(keywords).most_common(10)]

    return most_common


# The Clean Command is here :)
if args.clean:
    book_id = args.clean[0]
    text = read_book(book_id)
    cleaned = clean_header_footer(text)
    print(cleaned[:500])
