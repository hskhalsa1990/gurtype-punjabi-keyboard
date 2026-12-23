import unittest
from core import load_words, suggest

class Tests(unittest.TestCase):
    def test_words_and_suggest(self):
        df = load_words()
        self.assertTrue(df.word.is_unique)
        self.assertIn("ਪੰਜਾਬੀ", suggest("ਪੰਜਬੀ", dict(zip(df.word, df.freq))))

if __name__ == "__main__":
    unittest.main()
