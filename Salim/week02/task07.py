# Простое ли число: 17 → да, 21 → нет. Потом все простые до 100.

initial_number = int(input("Введите число: "))
counter = 0
n = abs(initial_number)
for i in range(1, n + 1):
    number = n / i
    #print(f"{n} / {i} = {number}")
    if number % 1 == 0:
        counter += 1
        #print(f"counter: {counter}")

if initial_number < 1:
    print(f"Число {initial_number} меньше 1, оно не может быть простым")
elif counter == 2:
        print(f"{initial_number} является простым")
else:
    print(f"{initial_number} не является простым")

primes = []

for num in range(2, 101):  
    is_prime = True
    for divisor in range(2, num): 
        if num % divisor == 0:
            is_prime = False
            break                 

    if is_prime:
        primes.append(num)

print("Простые числа до 100:", primes)
