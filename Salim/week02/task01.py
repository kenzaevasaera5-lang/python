# Вывести числа от 1 до n; потом от n до 1; потом только чётные.
negative_number = True
while negative_number:
    n = int(input("Введите чисто: "))
    if n > 0:
        negative_number = False
    else:
        print("Число не может быть отрицательным")

for i in range(1, n + 1, 1):
    print(i)

negative_number = True
while negative_number:
    n = int(input("Введите число для убывания: "))
    if n > 0:
        negative_number = False
    else:
        print("Число не может быть отрицательным")

for i in range(n, 0, -1):
    print(i)

negative_number = True
while negative_number:
    n = int(input("Введите число (выведется только четные ответы): "))
    if n > 0:
        negative_number = False
    else:
        print("Число не может быть отрицательным")

for i in range(2, n+1, 2):
    print(i)