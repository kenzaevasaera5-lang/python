#[ ] Калькулятор: два числа и знак + - * /; деление на 0 → понятное сообщение.
a, operand, b = input("Введите 2 числа и знак (A + - * / B): ").split()

if operand == "/":
    if float(b) != 0:
        print(float(a) / float(b))    
    else:
        print("на ноль делить нельзя")   
elif operand == "*":
    print(float(a) * float(b))
elif operand == "+":
    print(float(a) + float(b))
elif operand == "-":
    print(float(a) - float(b))
else:
    print("неизвестный знак")