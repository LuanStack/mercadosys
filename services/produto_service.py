
import mysql.connector
from decimal import Decimal, InvalidOperation

from repositories import produto_repository
from repositories import categoria_repository


def converter_para_reais(valor):
    try:
        numero = Decimal(valor.strip().replace(",", "."))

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

    if not numero.is_finite() or numero < 0:
      raise ValueError

    if numero != round(numero, 3):
      raise ValueError

    return round(numero, 3)

  except (InvalidOperation, ValueError, AttributeError):
    raise ValueError(
        "Informe uma quantidade válida, com no máximo três casas decimais."
    )


def cadastrar_produto(
    categoria_id,
    nome,
    codigo_barras,
    descricao,
    preco_custo,
    preco_venda,
    quantidade_estoque,
    estoque_minimo
):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome do produto é obrigatório.")

    if len(nome) > 150:
        raise ValueError("O nome deve ter no máximo 150 caracteres.")

    categoria = categoria_repository.buscar_por_id(categoria_id)

    if not categoria:
        raise ValueError("A categoria informada não existe.")

    custo = converter_para_reais(preco_custo)
    venda = converter_para_reais(preco_venda)

    if venda <= 0:
        raise ValueError("O preço de venda deve ser maior que zero.")

    if venda < custo:
        raise ValueError("O preço de venda não pode ser menor que o custo.")

    quantidade = converter_para(quantidade_estoque)
    minimo = converter_para(estoque_minimo)

    dados = {
        "categoria_id": categoria_id,
        "nome": nome,
        "codigo_barras": codigo_barras.strip() or None,
        "descricao": descricao.strip() or None,
        "preco_custo": custo,
        "preco_venda": venda,
        "quantidade_estoque": quantidade,
        "estoque_minimo": minimo
    }

    try:
        return produto_repository.cadastrar(dados)
    except mysql.connector.IntegrityError:
        raise ValueError(
            "Não foi possível cadastrar. Verifique se o código de barras já existe."
        )


def listar_produtos():
    return produto_repository.listar_todos()


def pesquisar_produtos(termo):
    termo = termo.strip()

    if not termo:
        raise ValueError("Informe o nome ou código de barras.")

    return produto_repository.buscar_por_nome_ou_codigo(termo)


def editar_produto(produto_id, dados):
    produto = produto_repository.buscar_por_id(produto_id)

    if not produto:
        raise ValueError("Produto não encontrado.")

    if not produto["ativo"]:
        raise ValueError("Não é possível editar um produto desativado.")

    nome = dados["nome"].strip()

    if not nome:
        raise ValueError("O nome do produto é obrigatório.")

    categoria = categoria_repository.buscar_por_id(
        dados["categoria_id"]
    )

    if not categoria:
        raise ValueError("A categoria informada não existe.")

    custo = converter_para_reais(dados["preco_custo"])
    venda = converter_para_reais(dados["preco_venda"])

    if venda <= 0:
        raise ValueError("O preço de venda deve ser maior que zero.")

    if venda < custo:
        raise ValueError("O preço de venda não pode ser menor que o custo.")

    minimo = converter_para(
        dados["estoque_minimo"]
    )

    dados_atualizados = {
        "categoria_id": dados["categoria_id"],
        "nome": nome,
        "codigo_barras": dados["codigo_barras"].strip() or None,
        "descricao": dados["descricao"].strip() or None,
        "preco_custo": custo,
        "preco_venda": venda,
        "estoque_minimo": minimo
    }

    try:
        produto_repository.atualizar(produto_id, dados_atualizados)
    except mysql.connector.IntegrityError:
        raise ValueError(
            "Não foi possível atualizar. Verifique o código de barras."
        )


def desativar_produto(produto_id):
    produto = produto_repository.buscar_por_id(produto_id)

    if not produto:
        raise ValueError("Produto não encontrado.")

    if not produto["ativo"]:
        raise ValueError("Esse produto já está desativado.")

    produto_repository.desativar(produto_id)
