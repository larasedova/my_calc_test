import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from calculator import calculator, is_even, safe_divide


class TestCalculator(unittest.TestCase):
    def test_operations(self):
        cases = [
            ('add', 5, 3, 8),
            ('add', -5, -3, -8),
            ('add', 0, 10, 10),
            ('subtract', 10, 4, 6),
            ('subtract', -3, -7, 4),
            ('multiply', 3, 4, 12),
            ('multiply', -2, 5, -10),
            ('multiply', 0, 100, 0),
            ('divide', 10, 2, 5),
            ('divide', 7, 2, 3.5),
            ('divide', -15, -5, 3),
        ]
        for op, a, b, expected in cases:
            with self.subTest(op=op, a=a, b=b):
                self.assertEqual(calculator(a, b, op), expected)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError) as cm:
            calculator(10, 0, 'divide')
        self.assertEqual(str(cm.exception), "Деление на ноль невозможно")

    def test_invalid_operation(self):
        with self.assertRaises(ValueError) as cm:
            calculator(5, 3, 'power')
        self.assertIn("Неизвестная операция", str(cm.exception))


class TestIsEven(unittest.TestCase):
    def test_even_odd(self):
        cases = [
            (2, True), (1, False), (0, True),
            (-2, True), (-1, False),
            (1000000, True), (1000001, False)
        ]
        for num, expected in cases:
            with self.subTest(num=num):
                self.assertEqual(is_even(num), expected)


class TestSafeDivide(unittest.TestCase):
    def test_normal_division(self):
        cases = [
            (10, 2, 5),
            (7, 2, 3.5),
            (5.5, 2, 2.75),
            (-9, 3, -3),
            (0, 5, 0),
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(safe_divide(a, b), expected)

    def test_divide_by_zero(self):
        for b in [0, 0.0]:
            with self.subTest(b=b):
                with self.assertRaises(ZeroDivisionError) as cm:
                    safe_divide(10, b)
                self.assertEqual(str(cm.exception), "Деление на ноль невозможно")

    def test_invalid_types(self):
        invalid_inputs = ["10", [2], None]
        for a in invalid_inputs:
            with self.subTest(a=a):
                with self.assertRaises(TypeError):
                    safe_divide(a, 2)
        for b in invalid_inputs:
            with self.subTest(b=b):
                with self.assertRaises(TypeError):
                    safe_divide(10, b)


class IntegrationTests(unittest.TestCase):
    def test_calculator_and_safe_divide_consistency(self):
        for a, b in [(10, 2), (7, 2), (-9, 3)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(calculator(a, b, 'divide'), safe_divide(a, b))

    def test_is_even_vs_modulo(self):
        for num in [2, 3, 0, -4, -5, 1000001]:
            with self.subTest(num=num):
                # is_even должно совпадать с num % 2 == 0
                self.assertEqual(is_even(num), (num % 2 == 0))


if __name__ == '__main__':
    # Простая проверка импорта
    try:
        from calculator import calculator, is_even, safe_divide
    except ImportError as e:
        print("❌ Ошибка импорта:", e)
        sys.exit(1)

    unittest.main(verbosity=2)