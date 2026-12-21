"""
Модуль двумерных фигур пакета geometry_pkg.

Содержит базовый класс Shape и 2D-фигуры Rectangle и Circle.
Все фигуры используют инкапсуляцию через @property с валидацией.
"""

from .constants import Constants


class Shape:
    """
    Базовый класс геометрической фигуры.

    Хранит имя фигуры и единицы измерения. Методы area() и
    perimeter() должны быть переопределены в наследниках.

    Attributes:
        name (str): имя фигуры.
        _units (str): единицы измерения.
    """

    def __init__(self, name, units=None):
        """
        Инициализирует фигуру.

        Args:
            name (str): имя фигуры.
            units (str, optional): единицы измерения. Если None,
                берётся значение по умолчанию из Constants.
        """
        self.name = name
        self._units = units if units is not None else Constants.default_units.value

    @property
    def units(self):
        """
        Возвращает единицы измерения фигуры.

        Returns:
            str: текущие единицы измерения.
        """
        return self._units

    @units.setter
    def units(self, value):
        """
        Устанавливает единицы измерения с валидацией.

        Args:
            value (str): новые единицы измерения.

        Raises:
            ValueError: если единицы не входят в допустимый список.
        """
        if value not in Constants.valid_units.value:
            raise ValueError(f"Недопустимые единицы: {value}")
        self._units = value

    def area(self):
        """
        Возвращает площадь фигуры.

        Должен быть переопределён в наследниках.

        Raises:
            NotImplementedError: метод не реализован в базовом классе.
        """
        raise NotImplementedError

    def perimeter(self):
        """
        Возвращает периметр (или аналог) фигуры.

        Должен быть переопределён в наследниках.

        Raises:
            NotImplementedError: метод не реализован в базовом классе.
        """
        raise NotImplementedError

    def display(self):
        """
        Возвращает строку с характеристиками фигуры.

        Returns:
            str: человекочитаемое описание фигуры.
        """
        return self.__str__()


class Rectangle(Shape):
    """
    Класс прямоугольника.

    Наследует Shape. Хранит ширину и высоту с валидацией.

    Attributes:
        width (float): ширина.
        height (float): высота.
    """

    def __init__(self, width, height, units=None):
        """
        Инициализирует прямоугольник.

        Args:
            width (float): ширина (положительное число).
            height (float): высота (положительное число).
            units (str, optional): единицы измерения.
        """
        super().__init__('Прямоугольник', units)
        self.width = width
        self.height = height

    @property
    def width(self):
        """
        Возвращает ширину прямоугольника.

        Returns:
            float: ширина.
        """
        return self._width

    @width.setter
    def width(self, value):
        """
        Устанавливает ширину с валидацией.

        Args:
            value (float): новая ширина.

        Raises:
            ValueError: если ширина не число или меньше/равна нулю.
        """
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Ширина должна быть положительным числом")
        self._width = float(value)

    @property
    def height(self):
        """
        Возвращает высоту прямоугольника.

        Returns:
            float: высота.
        """
        return self._height

    @height.setter
    def height(self, value):
        """
        Устанавливает высоту с валидацией.

        Args:
            value (float): новая высота.

        Raises:
            ValueError: если высота не число или меньше/равна нулю.
        """
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Высота должна быть положительным числом")
        self._height = float(value)

    def area(self):
        """
        Возвращает площадь прямоугольника.

        Returns:
            float: площадь (width * height).
        """
        return self.width * self.height

    def perimeter(self):
        """
        Возвращает периметр прямоугольника.

        Returns:
            float: периметр (2 * (width + height)).
        """
        return 2 * (self.width + self.height)

    def __str__(self):
        """
        Возвращает строковое представление прямоугольника.

        Returns:
            str: описание фигуры с размерами.
        """
        return (f"Прямоугольник ({self.width}x{self.height} {self.units}) "
                f"| Площадь: {self.area():.2f} {self.units}² "
                f"| Периметр: {self.perimeter():.2f} {self.units}")


class Circle(Shape):
    """
    Класс круга.

    Наследует Shape. Хранит радиус с валидацией.

    Attributes:
        radius (float): радиус.
    """

    def __init__(self, radius, units=None):
        """
        Инициализирует круг.

        Args:
            radius (float): радиус (положительное число).
            units (str, optional): единицы измерения.
        """
        super().__init__('Круг', units)
        self.radius = radius

    @property
    def radius(self):
        """
        Возвращает радиус круга.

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
            ValueError: если радиус не число или меньше/равен нулю.
        """
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self._radius = float(value)

    def area(self):
        """
        Возвращает площадь круга.

        Returns:
            float: площадь (pi * radius^2).
        """
        return Constants.pi.value * self.radius ** 2

    def perimeter(self):
        """
        Возвращает длину окружности.

        Returns:
            float: длина окружности (2 * pi * radius).
        """
        return 2 * Constants.pi.value * self.radius

    def __str__(self):
        """
        Возвращает строковое представление круга.

        Returns:
            str: описание фигуры с радиусом.
        """
        return (f"Круг (r={self.radius} {self.units}) "
                f"| Площадь: {self.area():.2f} {self.units}² "
                f"| Длина окружности: {self.perimeter():.2f} {self.units}")