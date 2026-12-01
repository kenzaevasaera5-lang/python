# [x] Максимум из трёх чисел без max(): 3 9 4 → 9

a, b, c = map(int, input("Введите 3 числа с пробелом между ними (Пример: 3 9 4): ").split())
# 3 9 4
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)