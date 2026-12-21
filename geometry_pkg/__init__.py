"""
Пакет geometry_pkg.

Пакет для работы с геометрическими фигурами (2D и 3D).
Предоставляет классы фигур, функции преобразования единиц
и сравнения фигур по площади.
"""

from .constants import Constants
from .shapes2d import *
from .shapes3d import *
from .utils import *

__version__ = '0.0.1'

__all__ = [
    'Constants',
    'Shape',
    'Rectangle',
    'Circle',
    'Cube',
    'Sphere',
    'convert_length',
    'convert_area',
    'convert_volume',
    'compare_shapes_by_area',
]