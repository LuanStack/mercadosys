
from database.connection import obter_conexao


def finalizar_venda(carrinho, forma_pagamento, valor_recebido_centavos):
    if not carrinho:
        raise ValueError("O carrinho está vazio.")

    formas_permitidas = ["DINHEIRO", "PIX", "CARTAO"]

    if forma_pagamento not in formas_permitidas:
        raise ValueError("Forma de pagamento inválida.")

    if valor_recebido_centavos < 0:
        raise ValueError("O valor recebido não pode ser negativo.")

    with obter_conexao() as conexao:
        conexao.execute("BEGIN IMMEDIATE")

        itens_processados = []
        total_centavos = 0

        # Valida os produtos e calcula o total da venda.
        for item in carrinho:
            produto_id = item["produto_id"]
            quantidade = item["quantidade_milesimos"]

            if quantidade <= 0:
                raise ValueError("A quantidade deve ser maior que zero.")

            produto = conexao.execute(
                """
                SELECT
                    id,
                    nome,
                    preco_venda_centavos,
                    quantidade_estoque_milesimos,
                    ativo
                FROM produtos
                WHERE id = ?
                """,
                (produto_id,)
            ).fetchone()

            if not produto:
                raise ValueError(
                    f"Produto de código {produto_id} não encontrado."
                )

            if not produto["ativo"]:
                raise ValueError(
                    f"O produto {produto['nome']} está desativado."
                )

            if quantidade > produto["quantidade_estoque_milesimos"]:
                raise ValueError(
                    f"Estoque insuficiente para {produto['nome']}."
                )

            preco_unitario = produto["preco_venda_centavos"]

            # Calcula o subtotal com arredondamento para centavos.
            subtotal = (
                preco_unitario * quantidade + 500
            ) // 1000

            total_centavos += subtotal

            itens_processados.append({
                "produto_id": produto_id,
                "nome": produto["nome"],
                "quantidade_milesimos": quantidade,
                "preco_unitario_centavos": preco_unitario,
                "subtotal_centavos": subtotal
            })

        # Valida o pagamento.
        if forma_pagamento == "DINHEIRO":
            if valor_recebido_centavos < total_centavos:
                raise ValueError("Valor recebido insuficiente.")

            troco_centavos = valor_recebido_centavos - total_centavos

        else:
            if valor_recebido_centavos != total_centavos:
                raise ValueError(
                    "O valor recebido deve corresponder ao total da venda."
                )

            troco_centavos = 0

        # Registra a venda.
        cursor = conexao.execute(
            """
            INSERT INTO vendas (
                total_centavos,
                forma_pagamento,
                valor_recebido_centavos,
                troco_centavos
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                total_centavos,
                forma_pagamento,
                valor_recebido_centavos,
                troco_centavos
            )
        )

        venda_id = cursor.lastrowid

        # Registra os itens e atualiza o estoque.
        for item in itens_processados:
            conexao.execute(
                """
                INSERT INTO itens_venda (
                    venda_id,
                    produto_id,
                    quantidade_milesimos,
                    preco_unitario_centavos,
                    subtotal_centavos
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    venda_id,
                    item["produto_id"],
                    item["quantidade_milesimos"],
                    item["preco_unitario_centavos"],
                    item["subtotal_centavos"]
                )
            )

            conexao.execute(
                """
                UPDATE produtos
                SET quantidade_estoque_milesimos =
                    quantidade_estoque_milesimos - ?
                WHERE id = ?
                """,
                (
                    item["quantidade_milesimos"],
                    item["produto_id"]
                )
            )

            conexao.execute(
                """
                INSERT INTO movimentacoes_estoque (
                    produto_id,
                    tipo,
                    quantidade_milesimos,
                    descricao
                )
                VALUES (?, 'SAIDA', ?, ?)
                """,
                (
                    item["produto_id"],
                    item["quantidade_milesimos"],
                    f"Venda número {venda_id}"
                )
            )

    return {
        "venda_id": venda_id,
        "total_centavos": total_centavos,
        "troco_centavos": troco_centavos
    }
