n=int(input("Введите число: "))
j=1
for i in range(1,n+1):
    if i:
        print("Количество чисел от 1 до", n, ":", j)
    j=j*1
    j*=i

print("факториал", n, ":", j)

