
from database.connection import obter_conexao


def cadastrar(dados):
    with obter_conexao() as conexao:
        cursor = conexao.execute(
            """
            INSERT INTO produtos (
                categoria_id,
                nome,
                codigo_barras,
                descricao,
                preco_custo_centavos,
                preco_venda_centavos,
                quantidade_estoque_milesimos,
                estoque_minimo_milesimos
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                dados["categoria_id"],
                dados["nome"],
                dados["codigo_barras"],
                dados["descricao"],
                dados["preco_custo_centavos"],
                dados["preco_venda_centavos"],
                dados["quantidade_estoque_milesimos"],
                dados["estoque_minimo_milesimos"]
            )
        )

        produto_id = cursor.lastrowid
        quantidade = dados["quantidade_estoque_milesimos"]

        if quantidade > 0:
            conexao.execute(
                """
                INSERT INTO movimentacoes_estoque (
                    produto_id,
                    tipo,
                    quantidade_milesimos,
                    descricao
                )
                VALUES (?, 'ENTRADA', ?, ?)
                """,
                (
                    produto_id,
                    quantidade,
                    "Estoque inicial do produto"
                )
            )

        return produto_id


def listar_todos():
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                p.id,
                p.nome,
                p.codigo_barras,
                p.preco_custo_centavos,
                p.preco_venda_centavos,
                p.quantidade_estoque_milesimos,
                p.estoque_minimo_milesimos,
                p.ativo,
                c.nome AS categoria_nome
            FROM produtos p
            INNER JOIN categorias c ON c.id = p.categoria_id
            ORDER BY p.nome
            """
        ).fetchall()


def buscar_por_id(produto_id):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT *
            FROM produtos
            WHERE id = ?
            """,
            (produto_id,)
        ).fetchone()


def buscar_por_nome_ou_codigo(termo):
    with obter_conexao() as conexao:
        return conexao.execute(
            """
            SELECT
                p.id,
                p.nome,
                p.codigo_barras,
                p.preco_venda_centavos,
                p.quantidade_estoque_milesimos,
                p.ativo,
                c.nome AS categoria_nome
            FROM produtos p
            INNER JOIN categorias c ON c.id = p.categoria_id
            WHERE p.nome LIKE ? COLLATE NOCASE
               OR p.codigo_barras = ?
            ORDER BY p.nome
            """,
            (f"%{termo}%", termo)
        ).fetchall()


def atualizar(produto_id, dados):
    with obter_conexao() as conexao:
        conexao.execute(
            """
            UPDATE produtos
            SET
                categoria_id = ?,
                nome = ?,
                codigo_barras = ?,
                descricao = ?,
                preco_custo_centavos = ?,
                preco_venda_centavos = ?,
                estoque_minimo_milesimos = ?
            WHERE id = ?
            """,
            (
                dados["categoria_id"],
                dados["nome"],
                dados["codigo_barras"],
                dados["descricao"],
                dados["preco_custo_centavos"],
                dados["preco_venda_centavos"],
                dados["estoque_minimo_milesimos"],
                produto_id
            )
        )


def desativar(produto_id):
    with obter_conexao() as conexao:
        conexao.execute(
            """
            UPDATE produtos
            SET ativo = 0
            WHERE id = ?
            """,
            (produto_id,)
        )
