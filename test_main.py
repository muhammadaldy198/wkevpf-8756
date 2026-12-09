import os
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(REPO, "main.py")
OUT = "/output/entry.txt"
EXPECTED = "I failed the bus CAPTCHA twice, then stubbed my toe at 3am and invented a swear, specifically for the IKEA bedframe."
INCUMBENT = "I am human because I spent twenty minutes hunting one sock while its mate watched me from the laundry."


class TestEntryGate(unittest.TestCase):
    def run_prog(self):
        if os.path.exists(OUT):
            os.remove(OUT)
        r = subprocess.run([sys.executable, MAIN], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(OUT, "rb") as f:
            raw = f.read()
        return raw.decode("utf-8"), raw

    def test_gate_1_to_250_utf8_nonblank_one_line(self):
        text, raw = self.run_prog()
        self.assertTrue(1 <= len(text) <= 250, len(text))
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)
        self.assertEqual(text, text.strip())
        self.assertEqual(raw.decode("utf-8"), text)

    def test_one_sentence_at_most_25_words_pivot_last(self):
        text, _ = self.run_prog()
        self.assertLessEqual(len(text.split()), 25)
        self.assertEqual(sum(text.count(c) for c in ".!?"), 1)
        self.assertTrue(text.endswith("bedframe."))

    def test_exact_text_deterministic_and_differs_from_incumbent(self):
        self.assertNotEqual(EXPECTED, INCUMBENT)
        self.assertEqual(self.run_prog()[0], EXPECTED)
        self.assertEqual(self.run_prog()[0], EXPECTED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
