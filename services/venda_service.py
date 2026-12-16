
from decimal import Decimal, InvalidOperation

from repositories import venda_repository
from repositories import produto_repository


def converter_para_centavos(valor):
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))

        if not numero.is_finite() or numero < 0:
            raise ValueError

        centavos = numero * 100

        if centavos != centavos.to_integral_value():
            raise ValueError

        return int(centavos)

    except (InvalidOperation, ValueError, AttributeError):
        raise ValueError(
            "Informe um valor monetário válido, com no máximo duas casas decimais."
        )


def converter_para_milesimos(valor):
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))

        if not numero.is_finite() or numero <= 0:
            raise ValueError

        milesimos = numero * 1000

        if milesimos != milesimos.to_integral_value():
            raise ValueError

        return int(milesimos)

    except (InvalidOperation, ValueError, AttributeError):
        raise ValueError(
            "Informe uma quantidade válida, com até três casas decimais."
        )


def adicionar_ao_carrinho(carrinho, produto_id, quantidade):
    if not isinstance(produto_id, int) or isinstance(produto_id, bool):
        raise ValueError("Informe um código de produto válido.")

    quantidade_milesimos = converter_para_milesimos(quantidade)

    produto = produto_repository.buscar_por_id(produto_id)

    if not produto:
        raise ValueError("Produto não encontrado.")

    if not produto["ativo"]:
        raise ValueError("Esse produto está desativado.")

    quantidade_existente = 0

    for item in carrinho:
        if item["produto_id"] == produto_id:
            quantidade_existente = item["quantidade_milesimos"]
            break

    quantidade_total = quantidade_existente + quantidade_milesimos

    if quantidade_total > produto["quantidade_estoque_milesimos"]:
        raise ValueError("Quantidade superior ao estoque disponível.")

    for item in carrinho:
        if item["produto_id"] == produto_id:
            item["quantidade_milesimos"] = quantidade_total
            return

    carrinho.append({
        "produto_id": produto_id,
        "nome": produto["nome"],
        "quantidade_milesimos": quantidade_milesimos,
        "preco_unitario_centavos": produto["preco_venda_centavos"]
    })


def remover_do_carrinho(carrinho, produto_id):
    for indice, item in enumerate(carrinho):
        if item["produto_id"] == produto_id:
            del carrinho[indice]
            return

    raise ValueError("Produto não encontrado no carrinho.")


def alterar_quantidade(carrinho, produto_id, quantidade):
    quantidade_milesimos = converter_para_milesimos(quantidade)

    for item in carrinho:
        if item["produto_id"] == produto_id:
            produto = produto_repository.buscar_por_id(produto_id)

            if not produto or not produto["ativo"]:
                raise ValueError("Produto não disponível.")

            if quantidade_milesimos > produto["quantidade_estoque_milesimos"]:
                raise ValueError("Quantidade superior ao estoque disponível.")

            item["quantidade_milesimos"] = quantidade_milesimos
            return

    raise ValueError("Produto não encontrado no carrinho.")


def calcular_subtotal(item):
    return (
        item["preco_unitario_centavos"]
        * item["quantidade_milesimos"]
        + 500
    ) // 1000


def calcular_total(carrinho):
    return sum(calcular_subtotal(item) for item in carrinho)


def finalizar_venda(carrinho, forma_pagamento, valor_recebido):
    if not carrinho:
        raise ValueError("Não é possível finalizar um carrinho vazio.")

    formas_permitidas = ["DINHEIRO", "PIX", "CARTAO"]

    if forma_pagamento not in formas_permitidas:
        raise ValueError("Forma de pagamento inválida.")

    total_centavos = calcular_total(carrinho)
    valor_recebido_centavos = converter_para_centavos(valor_recebido)

    if forma_pagamento == "DINHEIRO":
        if valor_recebido_centavos < total_centavos:
            raise ValueError("Valor recebido insuficiente.")

    elif valor_recebido_centavos != total_centavos:
        raise ValueError(
            "O valor recebido deve corresponder ao total da venda."
        )

    return venda_repository.finalizar_venda(
        carrinho,
        forma_pagamento,
        valor_recebido_centavos
    )
