
from database.connection import obter_conexao


def cadastrar(nome, descricao=None):
    with obter_conexao() as conexao:
        cursor = conexao.execute(
            """
            INSERT INTO categorias (nome, descricao)
            VALUES (?, ?)
            """,
            (nome, descricao)
        )

        return cursor.lastrowid


def listar_todas():
    with obter_conexao() as conexao:
        categorias = conexao.execute(
            """
            SELECT id, nome, descricao
            FROM categorias
            ORDER BY nome
            """
        ).fetchall()

        return categorias


def buscar_por_nome(nome):
    with obter_conexao() as conexao:
        categoria = conexao.execute(
            """
            SELECT id, nome, descricao
            FROM categorias
            WHERE nome = ? COLLATE NOCASE
            """,
            (nome,)
        ).fetchone()

        return categoria

def buscar_por_id(categoria_id):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT id, nome, descricao
            FROM categorias
            WHERE id = ?
            """,
            (categoria_id,)
        ).fetchone()
