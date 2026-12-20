#!/usr/bin/env python
"""
Тесты для класса Constants (Enum).
Проверяет, что все константы пакета geometry_pkg имеют корректные значения.
"""
import unittest
from geometry_pkg.constants import Constants


class TestConstants(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса констант Constants.
    """

    def test_pi_value(self):
        """
        Проверяет, что число Пи близко к 3.14159.
        """
        import math
        self.assertAlmostEqual(Constants.pi.value, math.pi)

    def test_default_units(self):
        """
        Проверяет, что единицы по умолчанию — 'cm'.
        """
        self.assertEqual(Constants.default_units.value, 'cm')

    def test_valid_units_contains_cm(self):
        """
        Проверяет, что допустимые единицы содержат 'cm' и 'm'.
        """
        units = Constants.valid_units.value
        self.assertIn('cm', units)
        self.assertIn('m', units)
        self.assertIn('mm', units)
        self.assertIn('km', units)

    def test_unit_to_meters(self):
        """
        Проверяет, что коэффициент перевода метров в метры равен 1.0.
        """
        unit_map = Constants.unit_to_meters.value
        self.assertEqual(unit_map['m'], 1.0)
        self.assertEqual(unit_map['cm'], 0.01)
        self.assertEqual(unit_map['km'], 1000.0)


if __name__ == '__main__':
    unittest.main()