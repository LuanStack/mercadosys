
import sqlite3
from pathlib import Path


DIRETORIO_PROJETO = Path(__file__).resolve().parent.parent

CAMINHO_BANCO = DIRETORIO_PROJETO / "mercadosys.db"


def obter_conexao():
    conexao = sqlite3.connect(CAMINHO_BANCO)

    conexao.row_factory = sqlite3.Row

    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao
