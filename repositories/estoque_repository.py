
from database.connection import obter_conexao


def listar_estoque():
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                p.id,
                p.nome,
                c.nome AS categoria_nome,
                p.quantidade_estoque_milesimos,
                p.estoque_minimo_milesimos,
                p.ativo
            FROM produtos p
            INNER JOIN categorias c ON c.id = p.categoria_id
            WHERE p.ativo = 1
            ORDER BY p.nome
            """
        ).fetchall()


def buscar_produto(produto_id):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                id,
                nome,
                quantidade_estoque_milesimos,
                estoque_minimo_milesimos,
                ativo
            FROM produtos
            WHERE id = ?
            """,
            (produto_id,)
        ).fetchone()


def registrar_movimentacao(
    produto_id,
    tipo,
    quantidade_milesimos,
    descricao
):
    with obter_conexao() as conexao:
        conexao.execute("BEGIN IMMEDIATE")
        produto = conexao.execute(
            """
            SELECT quantidade_estoque_milesimos, ativo
            FROM produtos
            WHERE id = ?
            """,
            (produto_id,)
        ).fetchone()

        if not produto:
            raise ValueError("Produto não encontrado.")

        if not produto["ativo"]:
            raise ValueError("O produto está desativado.")

        quantidade_atual = produto["quantidade_estoque_milesimos"]

        if tipo == "ENTRADA":
            nova_quantidade = quantidade_atual + quantidade_milesimos

        elif tipo == "SAIDA":
            if quantidade_milesimos > quantidade_atual:
                raise ValueError("Estoque insuficiente.")

            nova_quantidade = quantidade_atual - quantidade_milesimos

        else:
            raise ValueError("Tipo de movimentação inválido.")

        conexao.execute(
            """
            UPDATE produtos
            SET quantidade_estoque_milesimos = ?
            WHERE id = ?
            """,
            (nova_quantidade, produto_id)
        )

        conexao.execute(
            """
            INSERT INTO movimentacoes_estoque (
                produto_id,
                tipo,
                quantidade_milesimos,
                descricao
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                produto_id,
                tipo,
                quantidade_milesimos,
                descricao
            )
        )


def ajustar_estoque(produto_id, quantidade_nova, descricao):
    with obter_conexao() as conexao:
        conexao.execute("BEGIN IMMEDIATE")
        produto = conexao.execute(
            """
            SELECT quantidade_estoque_milesimos, ativo
            FROM produtos
            WHERE id = ?
            """,
            (produto_id,)
        ).fetchone()

        if not produto:
            raise ValueError("Produto não encontrado.")

        if not produto["ativo"]:
            raise ValueError("O produto está desativado.")

        quantidade_atual = produto["quantidade_estoque_milesimos"]

        if quantidade_nova == quantidade_atual:
            raise ValueError("A quantidade informada já é a quantidade atual.")

        diferenca = abs(quantidade_nova - quantidade_atual)

        if quantidade_nova > quantidade_atual:
            detalhe = "Aumento"
        else:
            detalhe = "Redução"

        descricao_completa = f"{detalhe}: {descricao}"

        conexao.execute(
            """
            UPDATE produtos
            SET quantidade_estoque_milesimos = ?
            WHERE id = ?
            """,
            (quantidade_nova, produto_id)
        )

        conexao.execute(
            """
            INSERT INTO movimentacoes_estoque (
                produto_id,
                tipo,
                quantidade_milesimos,
                descricao
            )
            VALUES (?, 'AJUSTE', ?, ?)
            """,
            (
                produto_id,
                diferenca,
                descricao_completa
            )
        )


def listar_movimentacoes(produto_id=None):
    with obter_conexao() as conexao:
        consulta = """
            SELECT
                m.id,
                m.produto_id,
                p.nome AS produto_nome,
                m.tipo,
                m.quantidade_milesimos,
                m.descricao,
                m.data_criacao
            FROM movimentacoes_estoque m
            INNER JOIN produtos p ON p.id = m.produto_id
        """

        if produto_id is not None:
            consulta += " WHERE m.produto_id = ?"

            return conexao.execute(
                consulta + " ORDER BY m.id DESC",
                (produto_id,)
            ).fetchall()

        return conexao.execute(
            consulta + " ORDER BY m.id DESC"
        ).fetchall()
