import sys
import unittest

from database.connection import obter_conexao


class EnvironmentTest(unittest.TestCase):

    def test_python_version(self):
        self.assertGreaterEqual(sys.version_info.major, 3)

    def test_virtual_environment(self):
        self.assertNotEqual(
            sys.prefix,
            sys.base_prefix
        )

    def test_mysql_connection(self):
        conexao = obter_conexao()
        cursor = conexao.cursor()
        try:
            cursor.execute("SELECT 1")
            resultado = cursor.fetchone()
            self.assertEqual(resultado[0], 1)
        finally:
            cursor.close()
            conexao.close()


if __name__ == "__main__":
    unittest.main()