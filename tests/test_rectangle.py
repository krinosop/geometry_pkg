#!/usr/bin/env python
"""
Тесты для класса Rectangle.
"""
import unittest
from geometry_pkg.shapes2d import Rectangle


class TestRectangle(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Rectangle.
    """

    def test_create_valid_rectangle(self):
        """
        Проверяет создание прямоугольника с валидными данными.
        """
        rect = Rectangle(5, 3, 'cm')
        self.assertEqual(rect.width, 5.0)
        self.assertEqual(rect.height, 3.0)

    def test_area(self):
        """
        Проверяет, что площадь прямоугольника 5x3 равна 15.
        """
        rect = Rectangle(5, 3, 'cm')
        self.assertEqual(rect.area(), 15.0)

    def test_perimeter(self):
        """
        Проверяет, что периметр прямоугольника 5x3 равен 16.
        """
        rect = Rectangle(5, 3, 'cm')
        self.assertEqual(rect.perimeter(), 16.0)

    def test_invalid_width(self):
        """
        Проверяет, что отрицательная ширина вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Rectangle(-5, 3, 'cm')

    def test_invalid_height(self):
        """
        Проверяет, что нулевая высота вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Rectangle(5, 0, 'cm')

    def test_invalid_width_string(self):
        """
        Проверяет, что нечисловая ширина вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Rectangle('пять', 3, 'cm')

    def test_display_contains_area(self):
        """
        Проверяет, что метод display() содержит площадь.
        """
        rect = Rectangle(5, 3, 'cm')
        display = rect.display()
        self.assertIn('15.00', display)

    def test_str_representation(self):
        """
        Проверяет строковое представление прямоугольника.
        """
        rect = Rectangle(5, 3, 'cm')
        self.assertIn('Прямоугольник', str(rect))


if __name__ == '__main__':
    unittest.main()