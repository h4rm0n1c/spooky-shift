import unittest

import numpy as np

from decode import decode


class PairTests(unittest.TestCase):
    def setUp(self):
        self.a = np.random.default_rng(42).integers(256, size=(96, 160), dtype='uint8')

    def test_axes_and_signs(self):
        for x, y in [(0, 0), (16, 0), (-3, 0), (0, 4), (0, -7)]:
            with self.subTest(x=x, y=y):
                b = np.roll(self.a, (-y, -x), axis=(0, 1))
                b[40:60, 70:90] ^= 255
                shift, image = decode(self.a, b)
                self.assertEqual(shift, (x, y))
                self.assertEqual(image.getbbox(), (70+x, 40+y, 90+x, 60+y))

    def test_unsigned_underflow(self):
        a = np.zeros_like(self.a)
        self.assertEqual(decode(a, a+255)[1].getextrema(), (255, 255))

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            decode(self.a, self.a, 48)
