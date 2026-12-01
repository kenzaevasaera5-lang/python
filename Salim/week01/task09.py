#[x] Калькулятор: два числа и знак + - * /; деление на 0 → понятное сообщение.
a, operand, b = input("Введите 2 числа и знак (A + - * / B): ").split()

a = float(a)
b = float(b)

if operand == "/":
    if b != 0:
        print(a / b)    
    else:
        print("на ноль делить нельзя")   
elif operand == "*":
    print(a * b)
elif operand == "+":
    print(a + b)
elif operand == "-":
    print(a - b)
else:
    print("неизвестный знак")