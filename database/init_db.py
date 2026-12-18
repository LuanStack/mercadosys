from pathlib import Path
from database.connection import obter_conexao

CAMINHO_SCHEMA = Path(__file__).parent / "schema.sql"

def inicializar_banco_dados():
  conexao = obter_conexao()
  cursor = conexao.cursor()

  with open(CAMINHO_SCHEMA, "r", encoding="utf-8") as arquivo:
    sql = arquivo.read()

  # Executa cada comando separado por ";"
  for comando in sql.split(";"):
    if comando.strip():
      cursor.execute(comando)

  conexao.commit()
  cursor.close()
  conexao.close()
  print("Banco de dados criado com sucesso!")


if __name__ == "__main__":
  inicializar_banco_dados()