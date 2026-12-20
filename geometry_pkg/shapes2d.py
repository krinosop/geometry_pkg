#!/usr/bin/env python
"""
Модуль для работы с двумерными фигурами.
Содержит базовый класс Shape и его наследников: Rectangle, Circle.
"""
from .constants import Constants
import math


class Shape:
    """
    Базовый класс для представления двумерной фигуры.

    Атрибуты:
        _name: Название фигуры.
        _units: Единицы измерения.
    """

    def __init__(self, name, units=None):
        """
        Инициализирует объект Shape.

        :param name: Название фигуры.
        :param units: Единицы измерения (по умолчанию 'cm').
        """
        self._name = name
        self._units = units or Constants.default_units.value

    @property
    def name(self):
        """Возвращает название фигуры."""
        return self._name

    @property
    def units(self):
        """Возвращает единицы измерения."""
        return self._units

    @units.setter
    def units(self, value):
        """
        Устанавливает единицы измерения с проверкой.

        :param value: Единицы измерения.
        :raises ValueError: Если единицы недопустимы.
        """
        if value.lower() not in Constants.valid_units.value:
            raise ValueError(
                f"Недопустимые единицы: {value}. "
                f"Допустимые: {', '.join(Constants.valid_units.value)}"
            )
        self._units = value.lower()

    def area(self):
        """
        Возвращает площадь фигуры.
        Должен быть переопределён в наследниках.
        """
        raise NotImplementedError("Метод area() должен быть переопределён")

    def perimeter(self):
        """
        Возвращает периметр фигуры.
        Должен быть переопределён в наследниках.
        """
        raise NotImplementedError("Метод perimeter() должен быть переопределён")

    def display(self):
        """
        Отображает характеристики фигуры.
        :return: Форматированная строка.
        """
        return (f"Фигура: {self._name} | "
                f"Площадь: {self.area():.2f} {self._units}² | "
                f"Периметр: {self.perimeter():.2f} {self._units}")

    def __str__(self):
        return self.display()

    def __repr__(self):
        return f"{self.__class__.__name__}(units='{self._units}')"


class Rectangle(Shape):
    """
    Класс прямоугольника.
    Наследует от Shape и добавляет ширину и высоту.
    """

    def __init__(self, width, height, units=None):
        """
        Инициализирует прямоугольник.

        :param width: Ширина.
        :param height: Высота.
        :param units: Единицы измерения.
        :raises ValueError: Если стороны отрицательные.
        """
        super().__init__('Прямоугольник', units)
        self._width = None
        self._height = None
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        try:
            value = float(value)
            if value <= 0:
                raise ValueError(f"Ширина должна быть положительной: {value}")
            self._width = value
        except (ValueError, TypeError) as error:
            raise ValueError(f"Неверная ширина: {value}") from error

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        try:
            value = float(value)
            if value <= 0:
                raise ValueError(f"Высота должна быть положительной: {value}")
            self._height = value
        except (ValueError, TypeError) as error:
            raise ValueError(f"Неверная высота: {value}") from error

    def area(self):
        """Площадь прямоугольника: width * height."""
        return self._width * self._height

    def perimeter(self):
        """Периметр прямоугольника: 2 * (width + height)."""
        return 2 * (self._width + self._height)

    def display(self):
        return (f"{self._name} ({self._width}x{self._height} {self._units}) | "
                f"Площадь: {self.area():.2f} {self._units}² | "
                f"Периметр: {self.perimeter():.2f} {self._units}")


class Circle(Shape):
    """
    Класс круга.
    Наследует от Shape и добавляет радиус.
    """

    def __init__(self, radius, units=None):
        """
        Инициализирует круг.

        :param radius: Радиус.
        :param units: Единицы измерения.
        :raises ValueError: Если радиус отрицательный.
        """
        super().__init__('Круг', units)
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
        """Площадь круга: π * r²."""
        return Constants.pi.value * self._radius ** 2

    def perimeter(self):
        """Длина окружности: 2 * π * r."""
        return 2 * Constants.pi.value * self._radius

    def display(self):
        return (f"{self._name} (r={self._radius} {self._units}) | "
                f"Площадь: {self.area():.2f} {self._units}² | "
                f"Длина окружности: {self.perimeter():.2f} {self._units}")


if __name__ == '__main__':
    pass