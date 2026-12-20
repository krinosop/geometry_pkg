#!/usr/bin/env python
"""
Тесты для класса Circle.
"""
import unittest
import math
from geometry_pkg.shapes2d import Circle


class TestCircle(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Circle.
    """

    def test_create_valid_circle(self):
        """
        Проверяет создание круга с валидным радиусом.
        """
        circle = Circle(4, 'cm')
        self.assertEqual(circle.radius, 4.0)

    def test_area(self):
        """
        Проверяет, что площадь круга с r=4 равна π*16.
        """
        circle = Circle(4, 'cm')
        expected = math.pi * 16
        self.assertAlmostEqual(circle.area(), expected, places=5)

    def test_perimeter(self):
        """
        Проверяет, что длина окружности с r=4 равна 2*π*4.
        """
        circle = Circle(4, 'cm')
        expected = 2 * math.pi * 4
        self.assertAlmostEqual(circle.perimeter(), expected, places=5)

    def test_invalid_radius(self):
        """
        Проверяет, что отрицательный радиус вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Circle(-4, 'cm')

    def test_zero_radius(self):
        """
        Проверяет, что нулевой радиус вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Circle(0, 'cm')

    def test_display_contains_radius(self):
        """
        Проверяет, что display() содержит радиус.
        """
        circle = Circle(4, 'cm')
        self.assertIn('r=4', circle.display())


if __name__ == '__main__':
    unittest.main()