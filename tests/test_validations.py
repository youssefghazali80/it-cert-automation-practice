import unittest

from Course3.Lab4.validations import validate_user


class ValidateUserTests(unittest.TestCase):
    def test_valid_names(self):
        for name in ("alex", "a.b_2", "_user", ".user"):
            with self.subTest(name=name):
                self.assertTrue(validate_user(name, 3))

    def test_invalid_names(self):
        for name in ("", "ab", "1abc", "ABC", "a b", "a-b", "name\n", "álex"):
            with self.subTest(name=name):
                self.assertFalse(validate_user(name, 3))

    def test_exact_minimum_length(self):
        self.assertTrue(validate_user("abc", 3))
        self.assertFalse(validate_user("abc", 4))

    def test_invalid_arguments(self):
        with self.assertRaises(TypeError):
            validate_user(42, 3)
        with self.assertRaises(ValueError):
            validate_user("alex", 0)


if __name__ == "__main__":
    unittest.main()
