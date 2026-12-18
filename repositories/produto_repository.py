from database.connection import obter_conexao


def cadastrar(dados):
  conexao = obter_conexao()
  cursor = conexao.cursor()

  colunas = ", ".join(dados.keys())
  marcadores = ", ".join(["%s"] * len(dados))

  cursor.execute(
      f"INSERT INTO produtos ({colunas}) VALUES ({marcadores})",
      tuple(dados.values()),
  )
  produto_id = cursor.lastrowid

  if dados["quantidade_estoque"] > 0:
    cursor.execute(
        "INSERT INTO movimentacoes_estoque (produto_id, tipo,"
        " quantidade, descricao) VALUES (%s, 'ENTRADA', %s, %s)",
        (
            produto_id,
            dados["quantidade_estoque"],
            "Estoque inicial do produto",
        ),
    )

  conexao.commit()
  cursor.close()
  conexao.close()
  return produto_id


def listar_todos():
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute("""
        SELECT p.*, c.nome AS categoria_nome
        FROM produtos p
        INNER JOIN categorias c ON c.id = p.categoria_id
        ORDER BY p.nome
    """)
  resultado = cursor.fetchall()

  cursor.close()
  conexao.close()
  return resultado


def buscar_por_id(produto_id):
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))
  resultado = cursor.fetchone()

  cursor.close()
  conexao.close()
  return resultado


def buscar_por_nome_ou_codigo(termo):
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute(
      """
        SELECT p.*, c.nome AS categoria_nome
        FROM produtos p
        INNER JOIN categorias c ON c.id = p.categoria_id
        WHERE p.nome LIKE %s OR p.codigo_barras = %s
        ORDER BY p.nome
    """,
      (f"%{termo}%", termo),
  )
  resultado = cursor.fetchall()

  cursor.close()
  conexao.close()
  return resultado


def atualizar(produto_id, dados):
  conexao = obter_conexao()
  cursor = conexao.cursor()

  campos = ", ".join(f"{chave} = %s" for chave in dados.keys())
  cursor.execute(
      f"UPDATE produtos SET {campos} WHERE id = %s",
      (*dados.values(), produto_id),
  )

  conexao.commit()
  cursor.close()
  conexao.close()


def desativar(produto_id):
  conexao = obter_conexao()
  cursor = conexao.cursor()

  cursor.execute("UPDATE produtos SET ativo = 0 WHERE id = %s", (produto_id,))

  conexao.commit()
  cursor.close()
  conexao.close()