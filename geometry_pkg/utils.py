#!/usr/bin/env python
"""
Модуль вспомогательных функций для пакета geometry_pkg.
Содержит функции преобразования единиц и сравнения фигур.
"""
from .constants import Constants


def convert_length(value, from_unit, to_unit):
    """
    Преобразует длину из одной единицы измерения в другую.

    :param value: Значение длины.
    :param from_unit: Исходная единица.
    :param to_unit: Целевая единица.
    :return: Преобразованное значение.
    :raises ValueError: Если единицы недопустимы.
    """
    valid = Constants.valid_units.value
    if from_unit not in valid:
        raise ValueError(f"Недопустимая исходная единица: {from_unit}")
    if to_unit not in valid:
        raise ValueError(f"Недопустимая целевая единица: {to_unit}")

    unit_map = Constants.unit_to_meters.value
    value_in_meters = value * unit_map[from_unit]
    return value_in_meters / unit_map[to_unit]


def convert_area(value, from_unit, to_unit):
    """
    Преобразует площадь из одной единицы в другую.
    """
    length_factor = convert_length(1, from_unit, to_unit)
    return value * (length_factor ** 2)


def convert_volume(value, from_unit, to_unit):
    """
    Преобразует объём из одной единицы в другую.
    """
    length_factor = convert_length(1, from_unit, to_unit)
    return value * (length_factor ** 3)


def compare_shapes_by_area(shape1, shape2):
    """
    Сравнивает две фигуры по площади.

    :param shape1: Первая фигура.
    :param shape2: Вторая фигура.
    :return: Строка с результатом сравнения.
    :raises ValueError: Если единицы измерения разные.
    """
    if shape1.units != shape2.units:
        raise ValueError(
            f"Нельзя сравнить фигуры с разными единицами: "
            f"{shape1.units} и {shape2.units}"
        )

    area1 = shape1.area()
    area2 = shape2.area()

    if area1 > area2:
        return f"{shape1.name} ({area1:.2f}) больше, чем {shape2.name} ({area2:.2f})"
    elif area1 < area2:
        return f"{shape1.name} ({area1:.2f}) меньше, чем {shape2.name} ({area2:.2f})"
    else:
        return f"{shape1.name} и {shape2.name} имеют одинаковую площадь ({area1:.2f})"


def shape_from_dict(data):
    """
    Создаёт фигуру из словаря (для десериализации).

    :param data: Словарь с параметрами фигуры.
    :return: Объект фигуры.
    """
    from .shapes2d import Rectangle, Circle
    from .shapes3d import Cube, Sphere

    shape_type = data.get('type')
    units = data.get('units', 'cm')

    if shape_type == 'rectangle':
        return Rectangle(data['width'], data['height'], units)
    elif shape_type == 'circle':
        return Circle(data['radius'], units)
    elif shape_type == 'cube':
        return Cube(data['edge'], units)
    elif shape_type == 'sphere':
        return Sphere(data['radius'], units)
    else:
        raise ValueError(f"Неизвестный тип фигуры: {shape_type}")


if __name__ == '__main__':
    # Тест модуля
    print("Тест преобразования единиц:")
    print(f"100 cm = {convert_length(100, 'cm', 'm')} m")
    print(f"1 km = {convert_length(1, 'km', 'm')} m")