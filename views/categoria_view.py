
from services import categoria_service


def cadastrar_categoria():
    print("\n--- CADASTRAR CATEGORIA ---")

    nome = input("Nome da categoria: ")
    descricao = input("Descrição (opcional): ")

    try:
        identificador = categoria_service.cadastrar_categoria(
            nome,
            descricao
        )

        print("\nCategoria cadastrada com sucesso!")
        print(f"Código: {identificador}")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def listar_categorias():
    print("\n--- LISTA DE CATEGORIAS ---")

    categorias = categoria_service.listar_categorias()

    if not categorias:
        print("Nenhuma categoria cadastrada.")
        return

    for categoria in categorias:
        print("-" * 40)
        print(f"Código: {categoria['id']}")
        print(f"Nome: {categoria['nome']}")
        print(f"Descrição: {categoria['descricao'] or 'Não informada'}")

    print("-" * 40)


def pesquisar_categoria():
    print("\n--- PESQUISAR CATEGORIA ---")

    nome = input("Digite o nome da categoria: ")

    try:
        categoria = categoria_service.pesquisar_categoria(nome)

        if categoria:
            print("\nCategoria encontrada!")
            print(f"Código: {categoria['id']}")
            print(f"Nome: {categoria['nome']}")
            print(f"Descrição: {categoria['descricao'] or 'Não informada'}")
        else:
            print("\nCategoria não encontrada.")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def menu_categorias():
    while True:
        print("\n========== CATEGORIAS ==========")
        print("1 - Cadastrar categoria")
        print("2 - Listar categorias")
        print("3 - Pesquisar categoria")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_categoria()

        elif opcao == "2":
            listar_categorias()

        elif opcao == "3":
            pesquisar_categoria()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida. Tente novamente.")
