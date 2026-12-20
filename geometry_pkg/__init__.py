#!/usr/bin/env python
"""
Пакет geometry_pkg для работы с геометрическими фигурами.
Поддерживает 2D и 3D фигуры, преобразование единиц и сравнение.
"""
from .constants import Constants
from .shapes2d import Shape, Rectangle, Circle
from .shapes3d import Cube, Sphere
from .utils import (
    convert_length, convert_area, convert_volume,
    compare_shapes_by_area, shape_from_dict
)

__version__ = '1.0.0'
__author__ = 'Your Name'

__all__ = [
    'Constants',
    'Shape', 'Rectangle', 'Circle',
    'Cube', 'Sphere',
    'convert_length', 'convert_area', 'convert_volume',
    'compare_shapes_by_area', 'shape_from_dict',
]