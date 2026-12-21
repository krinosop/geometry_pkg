"""
Модуль трёхмерных фигур пакета geometry_pkg.

Содержит классы Cube и Sphere, наследующие базовый класс Shape.
"""

from .constants import Constants
from .shapes2d import Shape


class Cube(Shape):
    """
    Класс куба.

    Наследует Shape. Хранит длину ребра с валидацией.

    Attributes:
        edge (float): длина ребра.
    """

    def __init__(self, edge, units=None):
        """
        Инициализирует куб.

        Args:
            edge (float): длина ребра (положительное число).
            units (str, optional): единицы измерения.
        """
        super().__init__('Куб', units)
        self.edge = edge

    @property
    def edge(self):
        """
        Возвращает длину ребра куба.

        Returns:
            float: длина ребра.
        """
        return self._edge

    @edge.setter
    def edge(self, value):
        """
        Устанавливает длину ребра с валидацией.

        Args:
            value (float): новая длина ребра.

        Raises:
            ValueError: если значение не число или меньше/равно нулю.
        """
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Ребро должно быть положительным числом")
        self._edge = float(value)

    def area(self):
        """
        Возвращает площадь поверхности куба.

        Returns:
            float: площадь поверхности (6 * edge^2).
        """
        return 6 * self.edge ** 2

    def perimeter(self):
        """
        Возвращает сумму длин всех рёбер куба.

        Returns:
            float: сумма рёбер (12 * edge).
        """
        return 12 * self.edge

    def volume(self):
        """
        Возвращает объём куба.

        Returns:
            float: объём (edge^3).
        """
        return self.edge ** 3

    def __str__(self):
        """
        Возвращает строковое представление куба.

        Returns:
            str: описание фигуры с ребром.
        """
        return (f"Куб (edge={self.edge} {self.units}) "
                f"| Площадь пов.: {self.area():.2f} {self.units}² "
                f"| Объём: {self.volume():.2f} {self.units}³")


class Sphere(Shape):
    """
    Класс сферы.

    Наследует Shape. Хранит радиус с валидацией.

    Attributes:
        radius (float): радиус.
    """

    def __init__(self, radius, units=None):
        """
        Инициализирует сферу.

        Args:
            radius (float): радиус (положительное число).
            units (str, optional): единицы измерения.
        """
        super().__init__('Сфера', units)
        self.radius = radius

    @property
    def radius(self):
        """
        Возвращает радиус сферы.

        Returns:
            float: радиус.
        """
        return self._radius

    @radius.setter
    def radius(self, value):
        """
        Устанавливает радиус с валидацией.

        Args:
            value (float): новый радиус.

        Raises:
            ValueError: если значение не число или меньше/равно нулю.
        """
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self._radius = float(value)

    def area(self):
        """
        Возвращает площадь поверхности сферы.

        Returns:
            float: площадь поверхности (4 * pi * radius^2).
        """
        return 4 * Constants.pi.value * self.radius ** 2

    def perimeter(self):
        """
        Возвращает длину большого круга сферы.

        Returns:
            float: длина окружности большого круга (2 * pi * radius).
        """
        return 2 * Constants.pi.value * self.radius

    def volume(self):
        """
        Возвращает объём сферы.

        Returns:
            float: объём ((4/3) * pi * radius^3).
        """
        return (4 / 3) * Constants.pi.value * self.radius ** 3

    def __str__(self):
        """
        Возвращает строковое представление сферы.

        Returns:
            str: описание фигуры с радиусом.
        """
        return (f"Сфера (r={self.radius} {self.units}) "
                f"| Площадь пов.: {self.area():.2f} {self.units}² "
                f"| Объём: {self.volume():.2f} {self.units}³")