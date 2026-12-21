#!/bin/bash
echo "Демонстрация Geometry Pkg v1.0.0"
echo ""

echo "1. Создаём прямоугольник:"
python -c "from geometry_pkg import Rectangle; r = Rectangle(5, 3, 'cm'); print(r)"
echo ""

echo "2. Создаём круг:"
python -c "from geometry_pkg import Circle; c = Circle(4, 'cm'); print(c)"
echo ""

echo "3. Создаём куб:"
python -c "from geometry_pkg import Cube; k = Cube(3, 'cm'); print(k)"
echo ""

echo "4. Создаём сферу:"
python -c "from geometry_pkg import Sphere; s = Sphere(4, 'cm'); print(s)"
echo ""

echo "5. Сравниваем прямоугольник и круг по площади:"
python -c "from geometry_pkg import Rectangle, Circle, compare_shapes_by_area; r = Rectangle(5, 3, 'cm'); c = Circle(4, 'cm'); print(compare_shapes_by_area(r, c))"
echo ""

echo "6. Сравниваем куб и сферу по площади:"
python -c "from geometry_pkg import Cube, Sphere, compare_shapes_by_area; k = Cube(3, 'cm'); s = Sphere(4, 'cm'); print(compare_shapes_by_area(k, s))"
echo ""

echo "7. Преобразуем единицы измерения:"
python -c "from geometry_pkg import convert_length; print(f'100 см = {convert_length(100, \"cm\", \"m\")} м'); print(f'1 км = {convert_length(1, \"km\", \"m\")} м')"
echo ""

echo "8. Преобразуем площадь:"
python -c "from geometry_pkg import convert_area; print(f'10000 см² = {convert_area(10000, \"cm\", \"m\")} м²')"
echo ""

echo "9. Запускаем полную демонстрацию:"
geometry_demo
echo ""

echo "Демонстрация завершена!"