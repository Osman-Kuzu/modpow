import unittest
import modpow as m

class T(unittest.TestCase):
    def test_known(self):
        self.assertEqual(m.modpow(2, 10, 1000), 24)
        self.assertEqual(m.modpow(5, 3, 13), pow(5, 3, 13))

    def test_bad_mod(self):
        with self.assertRaises(ValueError):
            m.modpow(2, 3, 0)


if __name__ == "__main__":
    unittest.main()
