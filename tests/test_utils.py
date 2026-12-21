#!/usr/bin/env python
"""
Тесты для вспомогательных функций из utils.py.
"""
import unittest
from geometry_pkg.utils import (
    convert_length,
    convert_area,
    convert_volume,
    compare_shapes_by_area
)
from geometry_pkg.shapes2d import Rectangle, Circle
from geometry_pkg.shapes3d import Cube, Sphere


class TestConvertLength(unittest.TestCase):
    """
    Тесты для функции convert_length.
    """

    def test_cm_to_m(self):
        """
        Проверяет перевод 100 см в метры.
        """
        self.assertEqual(convert_length(100, 'cm', 'm'), 1.0)

    def test_km_to_m(self):
        """
        Проверяет перевод 1 км в метры.
        """
        self.assertEqual(convert_length(1, 'km', 'm'), 1000.0)

    def test_m_to_cm(self):
        """
        Проверяет перевод 1 м в сантиметры.
        """
        self.assertEqual(convert_length(1, 'm', 'cm'), 100.0)

    def test_invalid_from_unit(self):
        """
        Проверяет, что недопустимая исходная единица вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            convert_length(100, 'попугаи', 'm')

    def test_invalid_to_unit(self):
        """
        Проверяет, что недопустимая целевая единица вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            convert_length(100, 'cm', 'аршины')


class TestConvertArea(unittest.TestCase):
    """
    Тесты для функции convert_area.
    """

    def test_cm2_to_m2(self):
        """
        Проверяет перевод 10000 см² в м² (должно быть 1 м²).
        """
        self.assertAlmostEqual(convert_area(10000, 'cm', 'm'), 1.0)


class TestConvertVolume(unittest.TestCase):
    """
    Тесты для функции convert_volume.
    """

    def test_cm3_to_m3(self):
        """
        Проверяет перевод 1000000 см³ в м³ (должно быть 1 м³).
        """
        self.assertAlmostEqual(convert_volume(1000000, 'cm', 'm'), 1.0)


class TestCompareShapes(unittest.TestCase):
    """
    Тесты для функции compare_shapes_by_area.
    """

    def test_rect_smaller_than_circle(self):
        """
        Проверяет, что прямоугольник 5x3 меньше круга r=4.
        """
        rect = Rectangle(5, 3, 'cm')
        circle = Circle(4, 'cm')
        result = compare_shapes_by_area(rect, circle)
        self.assertIn('меньше', result)

    def test_equal_areas(self):
        """
        Проверяет сравнение двух одинаковых прямоугольников.
        """
        r1 = Rectangle(5, 3, 'cm')
        r2 = Rectangle(5, 3, 'cm')
        result = compare_shapes_by_area(r1, r2)
        self.assertIn('одинаковую', result)

    def test_different_units_raises_error(self):
        """
        Проверяет, что сравнение фигур с разными единицами вызывает ValueError.
        """
        r1 = Rectangle(5, 3, 'cm')
        r2 = Rectangle(5, 3, 'm')
        with self.assertRaises(ValueError):
            compare_shapes_by_area(r1, r2)


if __name__ == '__main__':
    unittest.main()