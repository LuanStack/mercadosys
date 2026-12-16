
from database.connection import obter_conexao


def listar_vendas():
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                id,
                total_centavos,
                forma_pagamento,
                valor_recebido_centavos,
                troco_centavos,
                situacao,
                data_criacao
            FROM vendas
            ORDER BY id DESC
            """
        ).fetchall()


def buscar_venda_por_id(venda_id):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                id,
                total_centavos,
                forma_pagamento,
                valor_recebido_centavos,
                troco_centavos,
                situacao,
                data_criacao
            FROM vendas
            WHERE id = ?
            """,
            (venda_id,)
        ).fetchone()


def listar_itens_da_venda(venda_id):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                iv.id,
                iv.produto_id,
                p.nome AS produto_nome,
                iv.quantidade_milesimos,
                iv.preco_unitario_centavos,
                iv.subtotal_centavos
            FROM itens_venda iv
            INNER JOIN produtos p ON p.id = iv.produto_id
            WHERE iv.venda_id = ?
            ORDER BY iv.id
            """,
            (venda_id,)
        ).fetchall()
