
from decimal import Decimal

from services import historico_venda_service


def formatar_dinheiro(centavos):
    valor = Decimal(centavos) / 100
    return f"R$ {valor:.2f}".replace(".", ",")


def formatar_quantidade(milesimos):
    valor = Decimal(milesimos) / 1000
    return f"{valor:.3f}".replace(".", ",")


def listar_vendas():
    print("\n========== HISTÓRICO DE VENDAS ==========")

    vendas = historico_venda_service.listar_vendas()

    if not vendas:
        print("Nenhuma venda registrada.")
        return

    for venda in vendas:
        print("-" * 50)
        print(f"Código da venda: {venda['id']}")
        print(f"Data: {venda['data_criacao']}")
        print(f"Total: {formatar_dinheiro(venda['total_centavos'])}")
        print(f"Pagamento: {venda['forma_pagamento']}")
        print(f"Situação: {venda['situacao']}")

    print("-" * 50)


def consultar_detalhes_venda():
    print("\n========== DETALHES DA VENDA ==========")

    try:
        venda_id = int(input("Código da venda: "))

        venda = historico_venda_service.consultar_venda(venda_id)

        itens = historico_venda_service.consultar_itens_venda(
            venda_id
        )

        print("\n" + "=" * 50)
        print(f"VENDA Nº {venda['id']}")
        print("=" * 50)

        print(f"Data: {venda['data_criacao']}")
        print(f"Situação: {venda['situacao']}")
        print(f"Forma de pagamento: {venda['forma_pagamento']}")

        print("\n--- ITENS DA VENDA ---")

        for item in itens:
            print("-" * 45)
            print(f"Produto: {item['produto_nome']}")
            print(
                f"Quantidade: "
                f"{formatar_quantidade(item['quantidade_milesimos'])}"
            )
            print(
                f"Preço unitário: "
                f"{formatar_dinheiro(item['preco_unitario_centavos'])}"
            )
            print(
                f"Subtotal: "
                f"{formatar_dinheiro(item['subtotal_centavos'])}"
            )

        print("-" * 45)

        print(
            f"TOTAL: "
            f"{formatar_dinheiro(venda['total_centavos'])}"
        )

        print(
            f"Valor recebido: "
            f"{formatar_dinheiro(venda['valor_recebido_centavos'])}"
        )

        print(
            f"Troco: "
            f"{formatar_dinheiro(venda['troco_centavos'])}"
        )

        print("=" * 50)

    except ValueError as erro:
        print(f"\nErro: {erro}")


def menu_historico_vendas():
    while True:
        print("\n========== HISTÓRICO DE VENDAS ==========")
        print("1 - Listar todas as vendas")
        print("2 - Consultar detalhes de uma venda")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            listar_vendas()

        elif opcao == "2":
            consultar_detalhes_venda()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida.")
