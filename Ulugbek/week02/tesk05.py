n= int(input("Введите число: "))
while n>0:
    if n % 10 == 0:
        print(n)
    n=n//10
    print("Количество чисел от 1 до", n, ":", 1*n)
   