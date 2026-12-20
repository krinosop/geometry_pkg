#!/usr/bin/env python
"""
Модуль констант для пакета geometry_pkg.
Содержит класс Constants на базе Enum для хранения всех констант пакета.
"""
from enum import Enum
import math

# Значения констант
PI = math.pi
DEFAULT_UNITS = 'cm'
VALID_2D_SHAPES = ('rectangle', 'circle')
VALID_3D_SHAPES = ('cube', 'sphere')
VALID_UNITS = ('mm', 'cm', 'm', 'km', 'in', 'ft')

# Коэффициенты перевода в метры
UNIT_TO_METERS = {
    'mm': 0.001,
    'cm': 0.01,
    'm': 1.0,
    'km': 1000.0,
    'in': 0.0254,
    'ft': 0.3048,
}


class Constants(Enum):
    """
    Класс констант пакета geometry_pkg.

    Атрибуты:
        pi: Число Пи.
        default_units: Единицы измерения по умолчанию.
        valid_2d_shapes: Допустимые 2D фигуры.
        valid_3d_shapes: Допустимые 3D фигуры.
        valid_units: Допустимые единицы измерения.
        unit_to_meters: Словарь коэффициентов перевода в метры.
    """
    pi: float = PI
    default_units: str = DEFAULT_UNITS
    valid_2d_shapes: tuple = VALID_2D_SHAPES
    valid_3d_shapes: tuple = VALID_3D_SHAPES
    valid_units: tuple = VALID_UNITS
    unit_to_meters: dict = UNIT_TO_METERS


if __name__ == '__main__':
    # Тест модуля
    print("Константы пакета geometry_pkg:")
    for const in Constants:
        print(f"  {const.name}: {const.value}")