from persistencia import salvar_livros


def cadastrar_livro(livros):

    titulo = input("Digite o nome do livro: ")

    livros.append(titulo)

    salvar_livros(livros)

    print("Livro cadastrado com sucesso!")


def listar_livros(livros):

    if not livros:

        print("Nenhum livro cadastrado.")

    else:

        print("\n=== Livros ===")

        for indice, livro in enumerate(livros, start=1):
            print(f"{indice} - {livro}")


def remover_livro(livros):

    if not livros:

        print("Nenhum livro para remover.")

        return

    print("\n=== Livros ===")

    for indice, livro in enumerate(livros, start=1):
        print(f"{indice} - {livro}")

    try:
            numero = int(input("Digite o número do livro que deseja remover: "))
    except ValueError:
        print("Digite apenas números.")
        return

    if 1 <= numero <= len(livros):

        removido = livros.pop(numero - 1)

        salvar_livros(livros)

        print(f'" {removido}" removido com sucesso!')

    else:

        print("Número inválido.")


def editar_livro(livros):

    if not livros:
        print("Nenhum livro para edição.")
        return

    print("\n=== Livros ===")

    for indice, livro in enumerate(livros, start=1):
        print(f"{indice} - {livro}")

    try:
        numero = int(input('Digite o número do livro que deseja editar: '))
    except ValueError:
        print('Digite apenas números.')
        return

    if 1 <= numero <= len(livros):

        novo_titulo = input("Digite o novo nome do livro: ")

        livros[numero - 1] = novo_titulo

        salvar_livros(livros)

        print("Livro editado com sucesso!")

    else:
        print("Número inválido.")

def buscar_livro(livros):

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    busca = input("Digite o nome do livro que deseja buscar: ")

    encontrados = []

    for livro in livros:

        if busca.lower() in livro.lower():
            encontrados.append(livro)

    if encontrados:

        print("\n=== Livros encontrados ===")

        for livro in encontrados:
            print(f"- {livro}")

    else:

        print("Nenhum livro encontrado.")