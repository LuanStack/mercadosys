
from decimal import Decimal

from services import estoque_service


def formatar_quantidade(milesimos):
    valor = Decimal(milesimos) / 1000
    return f"{valor:.3f}".replace(".", ",")


def selecionar_produto():
    produtos = estoque_service.consultar_estoque()

    if not produtos:
        print("\nNenhum produto ativo cadastrado.")
        return None

    print("\n--- PRODUTOS DISPONÍVEIS ---")

    for produto in produtos:
        print(
            f"{produto['id']} - {produto['nome']} "
            f"| Estoque: {formatar_quantidade(produto['quantidade_estoque_milesimos'])}"
        )

    try:
        return int(input("\nCódigo do produto: "))
    except ValueError:
        print("\nInforme um código numérico válido.")
        return None


def mostrar_estoque():
    print("\n========== ESTOQUE ATUAL ==========")

    produtos = estoque_service.consultar_estoque()

    if not produtos:
        print("Nenhum produto ativo cadastrado.")
        return

    for produto in produtos:
        quantidade = produto["quantidade_estoque_milesimos"]
        minimo = produto["estoque_minimo_milesimos"]

        print("-" * 50)
        print(f"Código: {produto['id']}")
        print(f"Produto: {produto['nome']}")
        print(f"Categoria: {produto['categoria_nome']}")
        print(f"Quantidade: {formatar_quantidade(quantidade)}")
        print(f"Estoque mínimo: {formatar_quantidade(minimo)}")

        if quantidade <= minimo:
            print("ALERTA: Estoque baixo!")

    print("-" * 50)


def registrar_entrada():
    print("\n========== ENTRADA DE ESTOQUE ==========")

    produto_id = selecionar_produto()

    if produto_id is None:
        return

    quantidade = input("Quantidade recebida: ")
    descricao = input("Descrição da entrada: ")

    try:
        estoque_service.registrar_entrada(
            produto_id,
            quantidade,
            descricao
        )

        print("\nEntrada registrada com sucesso!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def registrar_saida():
    print("\n========== SAÍDA DE ESTOQUE ==========")

    produto_id = selecionar_produto()

    if produto_id is None:
        return

    quantidade = input("Quantidade retirada: ")
    descricao = input("Motivo da saída: ")

    try:
        estoque_service.registrar_saida(
            produto_id,
            quantidade,
            descricao
        )

        print("\nSaída registrada com sucesso!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def ajustar_estoque():
    print("\n========== AJUSTE DE ESTOQUE ==========")

    produto_id = selecionar_produto()

    if produto_id is None:
        return

    quantidade = input("Nova quantidade em estoque: ")
    descricao = input("Motivo do ajuste: ")

    try:
        estoque_service.ajustar_quantidade(
            produto_id,
            quantidade,
            descricao
        )

        print("\nEstoque ajustado com sucesso!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def mostrar_historico():
    print("\n========== HISTÓRICO DE MOVIMENTAÇÕES ==========")

    print("1 - Histórico de todos os produtos")
    print("2 - Histórico de um produto")

    opcao = input("\nEscolha uma opção: ").strip()

    try:
        if opcao == "1":
            movimentacoes = estoque_service.consultar_historico()

        elif opcao == "2":
            produto_id = selecionar_produto()

            if produto_id is None:
                return

            movimentacoes = estoque_service.consultar_historico(
                produto_id
            )

        else:
            print("\nOpção inválida.")
            return

        if not movimentacoes:
            print("\nNenhuma movimentação registrada.")
            return

        for movimentacao in movimentacoes:
            print("-" * 50)
            print(f"Código: {movimentacao['id']}")
            print(f"Produto: {movimentacao['produto_nome']}")
            print(f"Tipo: {movimentacao['tipo']}")
            print(
                "Quantidade: "
                f"{formatar_quantidade(movimentacao['quantidade_milesimos'])}"
            )
            print(f"Descrição: {movimentacao['descricao']}")
            print(f"Data: {movimentacao['data_criacao']}")

        print("-" * 50)

    except ValueError as erro:
        print(f"\nErro: {erro}")


def menu_estoque():
    while True:
        print("\n========== CONTROLE DE ESTOQUE ==========")
        print("1 - Consultar estoque atual")
        print("2 - Registrar entrada")
        print("3 - Registrar saída")
        print("4 - Ajustar estoque")
        print("5 - Consultar histórico")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            mostrar_estoque()

        elif opcao == "2":
            registrar_entrada()

        elif opcao == "3":
            registrar_saida()

        elif opcao == "4":
            ajustar_estoque()

        elif opcao == "5":
            mostrar_historico()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida.")
