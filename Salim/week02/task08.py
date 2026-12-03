# FizzBuzz от 1 до 100 (кратно 3 → Fizz, 5 → Buzz, обоим → FizzBuzz).
# if Number devided by 3 -> Fizz
# if devided by 5 -> Buzz
# if by both -> FizzBuzz

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(f"{i} -> FizzBuzz")
    elif i % 3 == 0:
        print(f"{i} -> Fizz")
    elif i % 5 == 0:
        print(f"{i} -> Buzz")
    else:
        print(i)