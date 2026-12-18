from database.connection import obter_conexao


def cadastrar(nome, descricao=None):
  conexao = obter_conexao()
  cursor = conexao.cursor()

  cursor.execute(
      "INSERT INTO categorias (nome, descricao) VALUES (%s, %s)",
      (nome, descricao),
  )
  conexao.commit()  # Obrigatório para salvar alterações
  id_criado = cursor.lastrowid

  cursor.close()
  conexao.close()
  return id_criado


def listar_todas():
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute("SELECT id, nome, descricao FROM categorias ORDER BY nome")
  resultado = cursor.fetchall()

  cursor.close()
  conexao.close()
  return resultado


def buscar_por_nome(nome):
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute(
      "SELECT id, nome, descricao FROM categorias WHERE nome = %s", (nome,)
  )
  resultado = cursor.fetchone()

  cursor.close()
  conexao.close()
  return resultado


def buscar_por_id(categoria_id):
  conexao = obter_conexao()
  cursor = conexao.cursor(dictionary=True)

  cursor.execute(
      "SELECT id, nome, descricao FROM categorias WHERE id = %s",
      (categoria_id,),
  )
  resultado = cursor.fetchone()

  cursor.close()
  conexao.close()
  return resultado