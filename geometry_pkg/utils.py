"""
Модуль вспомогательных функций пакета geometry_pkg.

Содержит функции преобразования единиц измерения и сравнения
фигур по площади.
"""

from .constants import Constants


def convert_length(value, from_unit, to_unit):
    """
    Преобразует длину из одной единицы в другую.

    Args:
        value (float): числовое значение длины.
        from_unit (str): исходная единица измерения.
        to_unit (str): целевая единица измерения.

    Returns:
        float: значение в целевых единицах.

    Raises:
        ValueError: если единицы не входят в допустимый список.
    """
    if from_unit not in Constants.valid_units.value:
        raise ValueError(f"Недопустимая единица: {from_unit}")
    if to_unit not in Constants.valid_units.value:
        raise ValueError(f"Недопустимая единица: {to_unit}")
    meters = value * Constants.unit_to_meters.value[from_unit]
    return meters / Constants.unit_to_meters.value[to_unit]


def convert_area(value, from_unit, to_unit):
    """
    Преобразует площадь из одной единицы в другую.

    Args:
        value (float): числовое значение площади.
        from_unit (str): исходная единица измерения длины.
        to_unit (str): целевая единица измерения длины.

    Returns:
        float: значение площади в целевых единицах.

    Raises:
        ValueError: если единицы не входят в допустимый список.
    """
    factor = convert_length(1, from_unit, to_unit)
    return value * factor ** 2


def convert_volume(value, from_unit, to_unit):
    """
    Преобразует объём из одной единицы в другую.

    Args:
        value (float): числовое значение объёма.
        from_unit (str): исходная единица измерения длины.
        to_unit (str): целевая единица измерения длины.

    Returns:
        float: значение объёма в целевых единицах.

    Raises:
        ValueError: если единицы не входят в допустимый список.
    """
    factor = convert_length(1, from_unit, to_unit)
    return value * factor ** 3


def compare_shapes_by_area(shape1, shape2):
    """
    Сравнивает две фигуры по площади.

    Args:
        shape1 (Shape): первая фигура.
        shape2 (Shape): вторая фигура.

    Returns:
        str: строка с результатом сравнения.

    Raises:
        ValueError: если у фигур разные единицы измерения.
    """
    if shape1.units != shape2.units:
        raise ValueError("Фигуры должны быть в одинаковых единицах измерения")
    a1 = shape1.area()
    a2 = shape2.area()
    if a1 < a2:
        return f"{shape1.name} ({a1:.2f}) меньше, чем {shape2.name} ({a2:.2f})"
    elif a1 > a2:
        return f"{shape1.name} ({a1:.2f}) больше, чем {shape2.name} ({a2:.2f})"
    else:
        return f"{shape1.name} и {shape2.name} имеют одинаковую площадь ({a1:.2f})"