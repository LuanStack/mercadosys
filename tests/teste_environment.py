
import sqlite3
import sys
import unittest


class EnvironmentTest(unittest.TestCase):

    def test_python_version(self):
        self.assertGreaterEqual(sys.version_info.major, 3)

    def test_virtual_environment(self):
        self.assertNotEqual(
            sys.prefix,
            sys.base_prefix
        )

    def test_sqlite_connection(self):
        connection = sqlite3.connect(":memory:")

        cursor = connection.cursor()
        cursor.execute("SELECT 1")

        result = cursor.fetchone()

        self.assertEqual(result[0], 1)

        connection.close()

    def test_sqlite_foreign_keys(self):
        connection = sqlite3.connect(":memory:")
        connection.execute("PRAGMA foreign_keys = ON")

        result = connection.execute(
            "PRAGMA foreign_keys"
        ).fetchone()

        self.assertEqual(result[0], 1)

        connection.close()


if __name__ == "__main__":
    unittest.main()
