#!/usr/bin/env python
"""
Тесты для класса Cube.
"""
import unittest
from geometry_pkg.shapes3d import Cube


class TestCube(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Cube.
    """

    def test_create_valid_cube(self):
        """
        Проверяет создание куба с валидным ребром.
        """
        cube = Cube(3, 'cm')
        self.assertEqual(cube.edge, 3.0)

    def test_area(self):
        """
        Проверяет, что площадь поверхности куба с edge=3 равна 54.
        Формула: 6 * edge^2 = 6 * 9 = 54.
        """
        cube = Cube(3, 'cm')
        self.assertEqual(cube.area(), 54.0)

    def test_volume(self):
        """
        Проверяет, что объём куба с edge=3 равен 27.
        Формула: edge^3 = 27.
        """
        cube = Cube(3, 'cm')
        self.assertEqual(cube.volume(), 27.0)

    def test_perimeter(self):
        """
        Проверяет, что сумма рёбер куба с edge=3 равна 36.
        Формула: 12 * edge = 36.
        """
        cube = Cube(3, 'cm')
        self.assertEqual(cube.perimeter(), 36.0)

    def test_invalid_edge(self):
        """
        Проверяет, что отрицательное ребро вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Cube(-3, 'cm')

    def test_display_contains_volume(self):
        """
        Проверяет, что display() содержит объём.
        """
        cube = Cube(3, 'cm')
        self.assertIn('27.00', cube.display())


if __name__ == '__main__':
    unittest.main()