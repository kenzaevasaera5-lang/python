a, operand, b = input("Введите 2 числа и знак (A + - * / B): ").split()
print (a, operand, b)

if int(b) == 0:
    print("на ноль делить нельзя")
elif operand == "/":   
    print(int(a) / int(b))
elif operand == "*":
    print(int(a) * int(b))
elif operand == "+":
    print(int(a) + int(b))
elif operand == "-":
    print(int(a) - int(b))
