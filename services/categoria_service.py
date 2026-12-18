
import mysql.connector

from repositories import categoria_repository


def cadastrar_categoria(nome, descricao=None):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome da categoria é obrigatório.")

    if len(nome) > 100:
        raise ValueError("O nome deve ter no máximo 100 caracteres.")

    if descricao:
        descricao = descricao.strip() or None

    if categoria_repository.buscar_por_nome(nome):
        raise ValueError("Essa categoria já está cadastrada.")

    try:
        return categoria_repository.cadastrar(nome, descricao)
    except mysql.connector.IntegrityError:
        raise ValueError("Não foi possível cadastrar essa categoria.")


def listar_categorias():
    return categoria_repository.listar_todas()


def pesquisar_categoria(nome):
    nome = nome.strip()

    if not nome:
        raise ValueError("Informe o nome da categoria.")

    return categoria_repository.buscar_por_nome(nome)
