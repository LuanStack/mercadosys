from database.connection import obter_conexao


def listar_vendas():
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM vendas ORDER BY id DESC")
    resultado = cursor.fetchall()

    cursor.close()
    conexao.close()
    return resultado


def buscar_venda_por_id(venda_id):
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM vendas WHERE id = %s", (venda_id,))
    resultado = cursor.fetchone()

    cursor.close()
    conexao.close()
    return resultado


def listar_itens_da_venda(venda_id):
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute(
        "SELECT iv.*, p.nome AS produto_nome FROM itens_venda iv INNER JOIN produtos p ON p.id = iv.produto_id WHERE iv.venda_id = %s",
        (venda_id,)
    )
    resultado = cursor.fetchall()

    cursor.close()
    conexao.close()
    return resultado