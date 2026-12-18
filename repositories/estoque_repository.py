from database.connection import obter_conexao


def listar_estoque():
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.*, c.nome AS categoria_nome
        FROM produtos p
        INNER JOIN categorias c ON c.id = p.categoria_id
        WHERE p.ativo = 1
        ORDER BY p.nome
    """)
    resultado = cursor.fetchall()

    cursor.close()
    conexao.close()
    return resultado


def buscar_produto(produto_id):
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))
    resultado = cursor.fetchone()

    cursor.close()
    conexao.close()
    return resultado


def registrar_movimentacao(produto_id, tipo, quantidade, descricao):
    produto = buscar_produto(produto_id)
    atual = produto["quantidade_estoque"]

    if tipo == "ENTRADA":
        nova = atual + quantidade
    elif tipo == "SAIDA":
        if quantidade > atual:
            raise ValueError("Estoque insuficiente.")
        nova = atual - quantidade
    else:
        raise ValueError("Tipo inválido.")

    conexao = obter_conexao()
    cursor = conexao.cursor()

    cursor.execute("UPDATE produtos SET quantidade_estoque = %s WHERE id = %s", (nova, produto_id))
    cursor.execute(
        "INSERT INTO movimentacoes_estoque (produto_id, tipo, quantidade, descricao) VALUES (%s, %s, %s, %s)",
        (produto_id, tipo, quantidade, descricao)
    )

    conexao.commit()
    cursor.close()
    conexao.close()


def ajustar_estoque(produto_id, quantidade_nova, descricao):
    produto = buscar_produto(produto_id)
    diferenca = abs(quantidade_nova - produto["quantidade_estoque"])

    conexao = obter_conexao()
    cursor = conexao.cursor()

    cursor.execute("UPDATE produtos SET quantidade_estoque = %s WHERE id = %s", (quantidade_nova, produto_id))
    cursor.execute(
        "INSERT INTO movimentacoes_estoque (produto_id, tipo, quantidade, descricao) VALUES (%s, 'AJUSTE', %s, %s)",
        (produto_id, diferenca, descricao)
    )

    conexao.commit()
    cursor.close()
    conexao.close()


def listar_movimentacoes(produto_id=None):
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    sql = """
        SELECT m.*, p.nome AS produto_nome
        FROM movimentacoes_estoque m
        INNER JOIN produtos p ON p.id = m.produto_id
    """
    if produto_id is not None:
        cursor.execute(sql + " WHERE m.produto_id = %s ORDER BY m.id DESC", (produto_id,))
    else:
        cursor.execute(sql + " ORDER BY m.id DESC")

    resultado = cursor.fetchall()
    cursor.close()
    conexao.close()
    return resultado