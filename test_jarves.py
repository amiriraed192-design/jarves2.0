import unittest
from derja import interpret
from jarves import notes_context


class LocalTests(unittest.TestCase):
    def test_phrase(self):
        self.assertIsInstance(interpret('kifech na3mel'), str)

    def test_missing_vault(self):
        self.assertIsInstance(notes_context('bonjour'), str)


if __name__ == '__main__':
    unittest.main()
