
import sqlite3
from decimal import Decimal, InvalidOperation

from repositories import produto_repository
from repositories import categoria_repository


def converter_para_centavos(valor):
    try:
        numero = Decimal(valor.strip().replace(",", "."))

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
        numero = Decimal(valor.strip().replace(",", "."))

        if not numero.is_finite() or numero < 0:
            raise ValueError

        milesimos = numero * 1000

        if milesimos != milesimos.to_integral_value():
            raise ValueError

        return int(milesimos)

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

    custo_centavos = converter_para_centavos(preco_custo)
    venda_centavos = converter_para_centavos(preco_venda)

    if venda_centavos <= 0:
        raise ValueError("O preço de venda deve ser maior que zero.")

    if venda_centavos < custo_centavos:
        raise ValueError("O preço de venda não pode ser menor que o custo.")

    quantidade_milesimos = converter_para_milesimos(quantidade_estoque)
    minimo_milesimos = converter_para_milesimos(estoque_minimo)

    dados = {
        "categoria_id": categoria_id,
        "nome": nome,
        "codigo_barras": codigo_barras.strip() or None,
        "descricao": descricao.strip() or None,
        "preco_custo_centavos": custo_centavos,
        "preco_venda_centavos": venda_centavos,
        "quantidade_estoque_milesimos": quantidade_milesimos,
        "estoque_minimo_milesimos": minimo_milesimos
    }

    try:
        return produto_repository.cadastrar(dados)
    except sqlite3.IntegrityError:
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

    custo_centavos = converter_para_centavos(dados["preco_custo"])
    venda_centavos = converter_para_centavos(dados["preco_venda"])

    if venda_centavos <= 0:
        raise ValueError("O preço de venda deve ser maior que zero.")

    if venda_centavos < custo_centavos:
        raise ValueError("O preço de venda não pode ser menor que o custo.")

    minimo_milesimos = converter_para_milesimos(
        dados["estoque_minimo"]
    )

    dados_atualizados = {
        "categoria_id": dados["categoria_id"],
        "nome": nome,
        "codigo_barras": dados["codigo_barras"].strip() or None,
        "descricao": dados["descricao"].strip() or None,
        "preco_custo_centavos": custo_centavos,
        "preco_venda_centavos": venda_centavos,
        "estoque_minimo_milesimos": minimo_milesimos
    }

    try:
        produto_repository.atualizar(produto_id, dados_atualizados)
    except sqlite3.IntegrityError:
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
