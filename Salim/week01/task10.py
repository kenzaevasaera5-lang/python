sides = input("Введите 3 стороны треугольника разделенными пробелом (пример 2 3 4): ").split()

if len(sides) == 3:
    a = int(sides[0])
    b = int(sides[1])
    c = int(sides[2])

    if a >= b + c or b >= a + c or c >= a + b:
        print("Треугольника с такими сторонами быть не может")
    elif a == b == c:
        print("Равносторонний")
    elif a == b != c or a == c != b or b == a != c or b == c != a or c == a != b or c == b != a:
        print("Равнобедренный")
    else:
        print("Разносторонний")
else:
    print("введено не верное количество сторон")
