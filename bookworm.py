import argparse
import requests

parser = argparse.ArgumentParser(prog="Bookworm", description="Ce programme permet de lire et utiliser un modele d'ia selon e que vous voulez. Voici les commandes disponibles :")
parser.add_argument("--lexdiv", nargs=1, type=int, help="Cette commende permet de mesurer la richeese vocabulaire d'un livre.")
args = parser.parse_args()
print(args.lexdiv)
def read_book(book_id):
    url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"
    response = requests.get(url)
    print(response.status_code)
    if response.status_code != 200:
        raise Exception("Livre Introuvable")
    return response.text
