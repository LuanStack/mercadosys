
from database.connection import obter_conexao, CAMINHO_BANCO


def inicializar_banco_dados():
    caminho_esquema = (
        CAMINHO_BANCO.parent / "database" / "schema.sql"
    )

    with obter_conexao() as conexao:
        with open(caminho_esquema, "r", encoding="utf-8") as arquivo:
            esquema = arquivo.read()

        conexao.executescript(esquema)

    print("Banco de dados inicializado com sucesso!")
    print(f"Localização: {CAMINHO_BANCO}")


if __name__ == "__main__":
    inicializar_banco_dados()
