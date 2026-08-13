import json
import os


ARQUIVO = os.path.join(os.path.dirname(__file__), "livros.json")


def carregar_livros():

    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:

        return json.load(arquivo)


def salvar_livros(livros):

    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:

        json.dump(livros, arquivo, ensure_ascii=False, indent=4)