import unittest

from extractors.facebook_reel import FacebookReelTitleIE


class TestFacebookReelTitle(unittest.TestCase):
    def test_short_title(self) -> None:
        self.assertEqual(FacebookReelTitleIE.filename_title('Una città', '42'), 'Una città')

    def test_multibyte_caption(self) -> None:
        title = FacebookReelTitleIE.filename_title('Città / mare: ' + '🌊' * 200, '42')
        self.assertTrue(title.startswith('Città'))
        self.assertNotIn('/', title)
        self.assertLessEqual(len(title.encode()), 120)

    def test_missing_title(self) -> None:
        self.assertEqual(FacebookReelTitleIE.filename_title('  ', '42'), 'Facebook Reel 42')
