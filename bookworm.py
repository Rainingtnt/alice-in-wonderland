import argparse
import requests

parser = argparse.ArgumentParser(prog="Bookworm", description="Ce programme permet de lire et utiliser un modele d'ia selon e que vous voulez. Voici les commandes disponibles :")
parser.add_argument("--lexdiv", nargs=1, type=int, help="Cette commende permet de mesurer la richeese vocabulaire d'un livre.")
args = parser.parse_args()
print(args.lexdiv)
def read_book(book_id):
    url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"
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
