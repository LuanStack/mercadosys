
from decimal import Decimal, InvalidOperation

from repositories import venda_repository
from repositories import produto_repository


def converter_para_reais(valor):
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))

        if not numero.is_finite() or numero < 0:
            raise ValueError

        if numero != round(numero, 2):
            raise ValueError

        return round(numero, 2)

    except (InvalidOperation, ValueError, AttributeError):
        raise ValueError(
            "Informe um valor monetário válido, com no máximo duas casas decimais."
        )


def converter_para(valor):
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))

        if not numero.is_finite() or numero <= 0:
            raise ValueError

        if numero != round(numero, 3):
            raise ValueError

        return round(numero, 3)

    except (InvalidOperation, ValueError, AttributeError):
        raise ValueError(
            "Informe uma quantidade válida, com até três casas decimais."
        )


def adicionar_ao_carrinho(carrinho, produto_id, quantidade):
    if not isinstance(produto_id, int) or isinstance(produto_id, bool):
        raise ValueError("Informe um código de produto válido.")

    quantidade = converter_para(quantidade)

    produto = produto_repository.buscar_por_id(produto_id)

    if not produto:
        raise ValueError("Produto não encontrado.")

    if not produto["ativo"]:
        raise ValueError("Esse produto está desativado.")

    quantidade_existente = 0

    for item in carrinho:
        if item["produto_id"] == produto_id:
            quantidade_existente = item["quantidade"]
            break

    quantidade_total = quantidade_existente + quantidade

    if quantidade_total > produto["quantidade_estoque"]:
        raise ValueError("Quantidade superior ao estoque disponível.")

    for item in carrinho:
        if item["produto_id"] == produto_id:
            item["quantidade"] = quantidade_total
            return

    carrinho.append({
        "produto_id": produto_id,
        "nome": produto["nome"],
        "quantidade": quantidade,
        "preco_unitario": produto["preco_venda"]
    })


def remover_do_carrinho(carrinho, produto_id):
    for indice, item in enumerate(carrinho):
        if item["produto_id"] == produto_id:
            del carrinho[indice]
            return

    raise ValueError("Produto não encontrado no carrinho.")


def alterar_quantidade(carrinho, produto_id, quantidade):
    quantidade = converter_para(quantidade)

    for item in carrinho:
        if item["produto_id"] == produto_id:
            produto = produto_repository.buscar_por_id(produto_id)

            if not produto or not produto["ativo"]:
                raise ValueError("Produto não disponível.")

            if quantidade > produto["quantidade_estoque"]:
                raise ValueError("Quantidade superior ao estoque disponível.")

            item["quantidade"] = quantidade
            return

    raise ValueError("Produto não encontrado no carrinho.")


def calcular_subtotal(item):
    preco = Decimal(str(item["preco_unitario"]))
    quantidade = Decimal(str(item["quantidade"]))
    return (preco * quantidade).quantize(Decimal("0.01"))


def calcular_total(carrinho):
    return sum(
        (calcular_subtotal(item) for item in carrinho),
        Decimal("0.00")
    )


def calcular_total(carrinho):
    return sum(calcular_subtotal(item) for item in carrinho)


def finalizar_venda(carrinho, forma_pagamento, valor_recebido):
    if not carrinho:
        raise ValueError("Não é possível finalizar um carrinho vazio.")

    formas_permitidas = ["DINHEIRO", "PIX", "CARTAO"]

    if forma_pagamento not in formas_permitidas:
        raise ValueError("Forma de pagamento inválida.")

    total = calcular_total(carrinho)
    valor_recebido = converter_para_reais(valor_recebido)

    if forma_pagamento == "DINHEIRO":
        if valor_recebido < total:
            raise ValueError("Valor recebido insuficiente.")

    elif valor_recebido != total:
        raise ValueError(
            "O valor recebido deve corresponder ao total da venda."
        )

    return venda_repository.finalizar_venda(
        carrinho,
        forma_pagamento,
        valor_recebido
    )
