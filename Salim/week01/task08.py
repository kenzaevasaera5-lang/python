score = int(input("Введите число от 0 до 100: "))
# 20
if 0 <= score <= 100:
    if score <= 20:
        print(f"{score} > F")
    elif 20 < score <= 40:
        print(f"{score} > D")
    elif 40 < score <= 60:
        print(f"{score} > C")
    elif 60 < score <= 80:
        print(f"{score} > B")
    elif 80 < score <= 100:
        print(f"{score} > A")
else:
    print("ошибка")