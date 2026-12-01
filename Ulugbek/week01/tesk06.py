a,b,c=map(int,input("Введите три числа: ").split())
if a>=b and a>=c:
    print(f"Наибольшее число: {a}")
elif b>=a and b>=c:
    print(f"Наибольшее число: {b}")
else:
    print(f"Наибольшее число: {c}")