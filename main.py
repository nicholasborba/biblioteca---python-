from persistencia import carregar_livros

from biblioteca import (
    cadastrar_livro,
    listar_livros,
    remover_livro,
    editar_livro,
    buscar_livro
)

livros = carregar_livros()


while True:

    print("\n=== Biblioteca ===")
    print("1 - Cadastrar livros")
    print("2 - Listar livros")
    print("3 - Remover livro")
    print("4 - Editar livros")
    print("5 - Buscar livro")
    print("6 - Sair")

    opção = input("Escolha uma opção: ")

    if opção == "1":

        cadastrar_livro(livros)

    elif opção == "2":

        listar_livros(livros)

    elif opção == "3":

        remover_livro(livros)

    elif opção == "4":

      editar_livro(livros)

    elif opção == "5":

        buscar_livro(livros)

    elif opção =="6":
        print(" Até logo! ")
        break

    else:

        print("Opção inválida.")




