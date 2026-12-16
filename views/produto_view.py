
from decimal import Decimal

from services import produto_service
from services import categoria_service


def formatar_dinheiro(centavos):
    valor = Decimal(centavos) / 100
    return f"R$ {valor:.2f}".replace(".", ",")


def formatar_quantidade(milesimos):
    valor = Decimal(milesimos) / 1000
    return f"{valor:.3f}".replace(".", ",")


def mostrar_produto(produto):
    print("-" * 45)
    print(f"Código: {produto['id']}")
    print(f"Nome: {produto['nome']}")
    print(f"Categoria: {produto['categoria_nome']}")
    print(f"Código de barras: {produto['codigo_barras'] or 'Não informado'}")
    print(f"Preço de venda: {formatar_dinheiro(produto['preco_venda_centavos'])}")
    print(f"Estoque: {formatar_quantidade(produto['quantidade_estoque_milesimos'])}")
    print(f"Situação: {'Ativo' if produto['ativo'] else 'Desativado'}")


def selecionar_categoria():
    categorias = categoria_service.listar_categorias()

    if not categorias:
        print("\nNenhuma categoria cadastrada.")
        print("Cadastre uma categoria antes de cadastrar produtos.")
        return None

    print("\n--- CATEGORIAS DISPONÍVEIS ---")

    for categoria in categorias:
        print(f"{categoria['id']} - {categoria['nome']}")

    try:
        return int(input("\nCódigo da categoria: "))
    except ValueError:
        print("Informe um código numérico válido.")
        return None


def cadastrar_produto():
    print("\n========== CADASTRAR PRODUTO ==========")

    categoria_id = selecionar_categoria()

    if categoria_id is None:
        return

    nome = input("Nome do produto: ")
    codigo_barras = input("Código de barras (opcional): ")
    descricao = input("Descrição (opcional): ")
    preco_custo = input("Preço de custo (ex.: 18,50): ")
    preco_venda = input("Preço de venda (ex.: 25,00): ")
    quantidade = input("Quantidade inicial em estoque: ")
    estoque_minimo = input("Estoque mínimo: ")

    try:
        produto_id = produto_service.cadastrar_produto(
            categoria_id,
            nome,
            codigo_barras,
            descricao,
            preco_custo,
            preco_venda,
            quantidade,
            estoque_minimo
        )

        print("\nProduto cadastrado com sucesso!")
        print(f"Código do produto: {produto_id}")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def listar_produtos():
    print("\n========== LISTA DE PRODUTOS ==========")

    produtos = produto_service.listar_produtos()

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        mostrar_produto(produto)

    print("-" * 45)


def pesquisar_produto():
    print("\n========== PESQUISAR PRODUTO ==========")

    termo = input("Nome ou código de barras: ")

    try:
        produtos = produto_service.pesquisar_produtos(termo)

        if not produtos:
            print("\nNenhum produto encontrado.")
            return

        for produto in produtos:
            mostrar_produto(produto)

    except ValueError as erro:
        print(f"\nErro: {erro}")


def editar_produto():
    print("\n========== EDITAR PRODUTO ==========")

    try:
        produto_id = int(input("Código do produto: "))

        categoria_id = selecionar_categoria()

        if categoria_id is None:
            return

        print("\nInforme os novos dados do produto.")

        dados = {
            "categoria_id": categoria_id,
            "nome": input("Novo nome: "),
            "codigo_barras": input("Novo código de barras (opcional): "),
            "descricao": input("Nova descrição (opcional): "),
            "preco_custo": input("Novo preço de custo: "),
            "preco_venda": input("Novo preço de venda: "),
            "estoque_minimo": input("Novo estoque mínimo: ")
        }

        produto_service.editar_produto(produto_id, dados)

        print("\nProduto atualizado com sucesso!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def desativar_produto():
    print("\n========== DESATIVAR PRODUTO ==========")

    try:
        produto_id = int(input("Código do produto: "))

        confirmacao = input(
            "Deseja realmente desativar este produto? (s/n): "
        ).strip().lower()

        if confirmacao != "s":
            print("\nOperação cancelada.")
            return

        produto_service.desativar_produto(produto_id)

        print("\nProduto desativado com sucesso!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def menu_produtos():
    while True:
        print("\n========== PRODUTOS ==========")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Pesquisar produto")
        print("4 - Editar produto")
        print("5 - Desativar produto")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto()

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            pesquisar_produto()

        elif opcao == "4":
            editar_produto()

        elif opcao == "5":
            desativar_produto()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida.")
