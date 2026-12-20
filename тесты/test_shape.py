#!/usr/bin/env python
"""
Тесты для класса Sphere.
"""
import unittest
import math
from geometry_pkg.shapes3d import Sphere


class TestSphere(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Sphere.
    """

    def test_create_valid_sphere(self):
        """
        Проверяет создание сферы с валидным радиусом.
        """
        sphere = Sphere(4, 'cm')
        self.assertEqual(sphere.radius, 4.0)

    def test_area(self):
        """
        Проверяет, что площадь поверхности сферы с r=4 равна 4*π*16.
        """
        sphere = Sphere(4, 'cm')
        expected = 4 * math.pi * 16
        self.assertAlmostEqual(sphere.area(), expected, places=5)

    def test_volume(self):
        """
        Проверяет, что объём сферы с r=4 равен (4/3)*π*64.
        """
        sphere = Sphere(4, 'cm')
        expected = (4 / 3) * math.pi * 64
        self.assertAlmostEqual(sphere.volume(), expected, places=5)

    def test_invalid_radius(self):
        """
        Проверяет, что отрицательный радиус вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Sphere(-4, 'cm')

    def test_display_contains_volume(self):
        """
        Проверяет, что display() содержит объём.
        """
        sphere = Sphere(4, 'cm')
        self.assertIn('268.08', sphere.display())


if __name__ == '__main__':
    unittest.main()