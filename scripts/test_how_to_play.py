from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class HowToPlayTests(unittest.TestCase):
    def test_both_locales_are_mobile_friendly_and_informational(self):
        for name, lang in [('how-to-play.html', 'en'), ('how-to-play-hi.html', 'hi')]:
            page = (ROOT / name).read_text()
            self.assertIn(f'<html lang="{lang}">', page)
            self.assertIn('name="viewport"', page)
            self.assertIn('href="terms-of-use.html"', page)
            self.assertIn('href="contest-rules.html"', page)
            for label in ['Single Spark', 'Double Dhamaka', 'Triple Thunder', 'Poll Pulse']:
                self.assertIn(label, page)
            self.assertNotIn('<script', page)
            self.assertNotIn('<form', page)

    def test_contest_rules_page_contains_scoring_and_settlement_guidance(self):
        page = (ROOT / 'contest-rules.html').read_text()
        self.assertIn('<html lang="en">', page)
        self.assertIn('name="viewport"', page)
        self.assertIn('href="how-to-play.html"', page)
        for heading in ['Eligibility and entry', 'Contest types', 'How scores are calculated',
                        'Rankings and prizes', 'Results and settlement']:
            self.assertIn(heading, page)
        self.assertIn('8,800 points', page)

if __name__ == '__main__':
    unittest.main()
