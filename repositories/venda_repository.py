from database.connection import obter_conexao
from decimal import Decimal


def finalizar_venda(carrinho, forma_pagamento, valor_recebido):
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)

    itens = []
    total = 0

    for item in carrinho:
        cursor.execute("SELECT * FROM produtos WHERE id = %s", (item["produto_id"],))
        produto = cursor.fetchone()
        qtd = item["quantidade"]

        if not produto or qtd > produto["quantidade_estoque"]:
            cursor.close()
            conexao.close()
            raise ValueError("Produto inválido ou estoque insuficiente.")

        preco = produto["preco_venda"]
        subtotal = (Decimal(str(preco)) * Decimal(str(qtd))).quantize(Decimal("0.01"))
        total += subtotal
        itens.append((item["produto_id"], qtd, preco, subtotal))

    troco = valor_recebido - total if forma_pagamento == "DINHEIRO" else 0
    if troco < 0:
        cursor.close()
        conexao.close()
        raise ValueError("Valor recebido insuficiente.")

    cursor.execute(
        "INSERT INTO vendas (total, forma_pagamento, valor_recebido, troco) VALUES (%s, %s, %s, %s)",
        (total, forma_pagamento, valor_recebido, troco)
    )
    venda_id = cursor.lastrowid

    for prod_id, qtd, preco, subtotal in itens:
        cursor.execute(
            "INSERT INTO itens_venda (venda_id, produto_id, quantidade, preco_unitario, subtotal) VALUES (%s, %s, %s, %s, %s)",
            (venda_id, prod_id, qtd, preco, subtotal)
        )
        cursor.execute(
            "UPDATE produtos SET quantidade_estoque = quantidade_estoque - %s WHERE id = %s",
            (qtd, prod_id)
        )
        cursor.execute(
            "INSERT INTO movimentacoes_estoque (produto_id, tipo, quantidade, descricao) VALUES (%s, 'SAIDA', %s, %s)",
            (prod_id, qtd, f"Venda {venda_id}")
        )

    conexao.commit()
    cursor.close()
    conexao.close()

    return {"venda_id": venda_id, "total": total, "troco": troco}