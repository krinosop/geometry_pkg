#!/usr/bin/env python
"""
Модуль для работы с трёхмерными фигурами.
Содержит классы Cube и Sphere, наследующие от Shape.
"""
from .shapes2d import Shape
from .constants import Constants


class Cube(Shape):
    """
    Класс куба.
    Наследует от Shape и добавляет длину ребра.
    """

    def __init__(self, edge, units=None):
        """
        Инициализирует куб.

        :param edge: Длина ребра.
        :param units: Единицы измерения.
        :raises ValueError: Если ребро отрицательное.
        """
        super().__init__('Куб', units)
        self._edge = None
        self.edge = edge

    @property
    def edge(self):
        return self._edge

    @edge.setter
    def edge(self, value):
        try:
            value = float(value)
            if value <= 0:
                raise ValueError(f"Ребро должно быть положительным: {value}")
            self._edge = value
        except (ValueError, TypeError) as error:
            raise ValueError(f"Неверное ребро: {value}") from error

    def area(self):
        """Площадь поверхности куба: 6 * edge²."""
        return 6 * self._edge ** 2

    def volume(self):
        """Объём куба: edge³."""
        return self._edge ** 3

    def perimeter(self):
        """Сумма длин всех рёбер: 12 * edge."""
        return 12 * self._edge

    def display(self):
        return (f"{self._name} (edge={self._edge} {self._units}) | "
                f"Площадь пов.: {self.area():.2f} {self._units}² | "
                f"Объём: {self.volume():.2f} {self._units}³")


class Sphere(Shape):
    """
    Класс сферы.
    Наследует от Shape и добавляет радиус.
    """

    def __init__(self, radius, units=None):
        """
        Инициализирует сферу.

        :param radius: Радиус.
        :param units: Единицы измерения.
        :raises ValueError: Если радиус отрицательный.
        """
        super().__init__('Сфера', units)
        self._radius = None
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        try:
            value = float(value)
            if value <= 0:
                raise ValueError(f"Радиус должен быть положительным: {value}")
            self._radius = value
        except (ValueError, TypeError) as error:
            raise ValueError(f"Неверный радиус: {value}") from error

    def area(self):
        """Площадь поверхности сферы: 4 * π * r²."""
        return 4 * Constants.pi.value * self._radius ** 2

    def volume(self):
        """Объём сферы: (4/3) * π * r³."""
        return (4 / 3) * Constants.pi.value * self._radius ** 3

    def perimeter(self):
        """Длина большого круга: 2 * π * r."""
        return 2 * Constants.pi.value * self._radius

    def display(self):
        return (f"{self._name} (r={self._radius} {self._units}) | "
                f"Площадь пов.: {self.area():.2f} {self._units}² | "
                f"Объём: {self.volume():.2f} {self._units}³")


if __name__ == '__main__':
    pass