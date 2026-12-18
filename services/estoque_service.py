
from decimal import Decimal, InvalidOperation

from repositories import estoque_repository


def converter_para(valor):
  try:
    numero = Decimal(str(valor).strip().replace(",", "."))

    if not numero.is_finite() or numero < 0:
      raise ValueError

    if numero != round(numero, 3):
      raise ValueError

    return round(numero, 3)

  except (InvalidOperation, ValueError, AttributeError):
    raise ValueError(
        "Informe uma quantidade válida, com no máximo três casas decimais."
    )
        


def validar_produto(produto_id):
    produto = estoque_repository.buscar_produto(produto_id)

    if not produto:
        raise ValueError("Produto não encontrado.")

    if not produto["ativo"]:
        raise ValueError("Não é possível movimentar um produto desativado.")

    return produto


def registrar_entrada(produto_id, quantidade, descricao):
    produto = validar_produto(produto_id)

    quantidade = converter_para(quantidade)

    if quantidade <= 0:
        raise ValueError("A quantidade de entrada deve ser maior que zero.")

    descricao = descricao.strip() or "Entrada de estoque"

    estoque_repository.registrar_movimentacao(
        produto_id,
        "ENTRADA",
        quantidade,
        descricao
    )


def registrar_saida(produto_id, quantidade, descricao):
    produto = validar_produto(produto_id)

    quantidade = converter_para(quantidade)

    if quantidade <= 0:
        raise ValueError("A quantidade de saída deve ser maior que zero.")

    if quantidade > produto["quantidade_estoque"]:
        raise ValueError("Estoque insuficiente para realizar essa saída.")

    descricao = descricao.strip() or "Saída de estoque"

    estoque_repository.registrar_movimentacao(
        produto_id,
        "SAIDA",
        quantidade,
        descricao
    )


def ajustar_quantidade(produto_id, quantidade, descricao):
    validar_produto(produto_id)

    quantidade = converter_para(quantidade)

    descricao = descricao.strip()

    if not descricao:
        raise ValueError("Informe o motivo do ajuste.")

    estoque_repository.ajustar_estoque(
        produto_id,
        quantidade,
        descricao
    )


def consultar_estoque():
    return estoque_repository.listar_estoque()


def consultar_historico(produto_id=None):
    if produto_id is not None:
        validar_produto(produto_id)

    return estoque_repository.listar_movimentacoes(produto_id)
