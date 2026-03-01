# import unittest

# def divide(a, b):
#     return a / b

# class TestMath(unittest.TestCase):
#     def test_divide(self):
#         self.assertEqual(divide(10, 2), 3)
#     def test_zero_division(self):
#         with self.assertRaises(FileNotFoundError):
#             divide(10, 0)

# unittest.main()

def divide(a, b):
    return a / b

def test_divide():
    assert divide(10, 2) == 5