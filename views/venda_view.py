
from decimal import Decimal

from services import venda_service
from services import produto_service


def formatar_dinheiro(valor):
    quantia = Decimal(str(valor)).quantize(Decimal("0.01"))
    return f"R$ {quantia:.2f}".replace(".", ",")


def formatar_quantidade(quantidade):
    valor = Decimal(str(quantidade)).quantize(Decimal("0.001"))
    return f"{valor:.3f}".replace(".", ",")


def mostrar_carrinho(carrinho):
    print("\n========== CARRINHO DE COMPRAS ==========")

    if not carrinho:
        print("O carrinho está vazio.")
        return

    for indice, item in enumerate(carrinho, start=1):
        subtotal = venda_service.calcular_subtotal(item)

        print("-" * 50)
        print(f"Item: {indice}")
        print(f"Produto: {item['nome']}")
        print(
            f"Quantidade: "
            f"{formatar_quantidade(item['quantidade'])}"
        )
        print(
            f"Preço unitário: "
            f"{formatar_dinheiro(item['preco_unitario'])}"
        )
        print(f"Subtotal: {formatar_dinheiro(subtotal)}")

    total = venda_service.calcular_total(carrinho)

    print("-" * 50)
    print(f"TOTAL DA COMPRA: {formatar_dinheiro(total)}")


def listar_produtos_disponiveis():
    print("\n========== PRODUTOS DISPONÍVEIS ==========")

    produtos = produto_service.listar_produtos()

    produtos = [
        produto for produto in produtos
        if produto["ativo"] and produto["quantidade_estoque"] > 0
    ]

    if not produtos:
        print("Nenhum produto disponível para venda.")
        return

    for produto in produtos:
        print("-" * 45)
        print(f"Código: {produto['id']}")
        print(f"Nome: {produto['nome']}")
        print(
            f"Preço: "
            f"{formatar_dinheiro(produto['preco_venda'])}"
        )
        print(
            f"Estoque: "
            f"{formatar_quantidade(produto['quantidade_estoque'])}"
        )


def adicionar_produto(carrinho):
    print("\n========== ADICIONAR PRODUTO ==========")

    listar_produtos_disponiveis()

    try:
        produto_id = int(input("\nCódigo do produto: "))
        quantidade = input("Quantidade: ")

        venda_service.adicionar_ao_carrinho(
            carrinho,
            produto_id,
            quantidade
        )

        print("\nProduto adicionado ao carrinho!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def remover_produto(carrinho):
    print("\n========== REMOVER PRODUTO ==========")

    if not carrinho:
        print("O carrinho está vazio.")
        return

    mostrar_carrinho(carrinho)

    try:
        produto_id = int(input("\nCódigo do produto: "))

        venda_service.remover_do_carrinho(
            carrinho,
            produto_id
        )

        print("\nProduto removido do carrinho!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def alterar_produto(carrinho):
    print("\n========== ALTERAR QUANTIDADE ==========")

    if not carrinho:
        print("O carrinho está vazio.")
        return

    mostrar_carrinho(carrinho)

    try:
        produto_id = int(input("\nCódigo do produto: "))
        quantidade = input("Nova quantidade: ")

        venda_service.alterar_quantidade(
            carrinho,
            produto_id,
            quantidade
        )

        print("\nQuantidade atualizada!")

    except ValueError as erro:
        print(f"\nErro: {erro}")


def finalizar_compra(carrinho):
    print("\n========== FINALIZAR COMPRA ==========")

    if not carrinho:
        print("O carrinho está vazio.")
        return

    mostrar_carrinho(carrinho)

    print("\nFORMAS DE PAGAMENTO")
    print("1 - Dinheiro")
    print("2 - PIX")
    print("3 - Cartão")

    opcao = input("\nEscolha a forma de pagamento: ").strip()

    formas_pagamento = {
        "1": "DINHEIRO",
        "2": "PIX",
        "3": "CARTAO"
    }

    forma_pagamento = formas_pagamento.get(opcao)

    if not forma_pagamento:
        print("\nForma de pagamento inválida.")
        return

    total = venda_service.calcular_total(carrinho)

    if forma_pagamento == "DINHEIRO":
        valor_recebido = input(
            f"Total: {formatar_dinheiro(total)}\n"
            "Valor recebido: R$ "
        )

    else:
        valor_recebido = Decimal(str(total)).quantize(Decimal("0.01"))

    confirmacao = input(
        "\nConfirmar finalização da venda? (s/n): "
    ).strip().lower()

    if confirmacao != "s":
        print("\nVenda cancelada pelo operador.")
        return

    try:
        resultado = venda_service.finalizar_venda(
            carrinho,
            forma_pagamento,
            valor_recebido
        )

        print("\n" + "=" * 45)
        print("          VENDA FINALIZADA!")
        print("=" * 45)
        print(f"Número da venda: {resultado['venda_id']}")
        print(f"Total: {formatar_dinheiro(resultado['total'])}")
        print(f"Pagamento: {forma_pagamento}")

        if forma_pagamento == "DINHEIRO":
            print(f"Troco: {formatar_dinheiro(resultado['troco'])}")

        print("=" * 45)

        carrinho.clear()

    except ValueError as erro:
        print(f"\nErro: {erro}")


def menu_vendas():
    carrinho = []

    while True:
        print("\n========== FRENTE DE CAIXA ==========")
        print("1 - Listar produtos disponíveis")
        print("2 - Adicionar produto ao carrinho")
        print("3 - Remover produto do carrinho")
        print("4 - Alterar quantidade")
        print("5 - Visualizar carrinho")
        print("6 - Finalizar compra")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            listar_produtos_disponiveis()

        elif opcao == "2":
            adicionar_produto(carrinho)

        elif opcao == "3":
            remover_produto(carrinho)

        elif opcao == "4":
            alterar_produto(carrinho)

        elif opcao == "5":
            mostrar_carrinho(carrinho)

        elif opcao == "6":
            finalizar_compra(carrinho)

        elif opcao == "0":
            if carrinho:
                confirmacao = input(
                    "O carrinho possui produtos. Deseja descartá-lo? (s/n): "
                ).strip().lower()

                if confirmacao != "s":
                    continue

            break

        else:
            print("\nOpção inválida.")
