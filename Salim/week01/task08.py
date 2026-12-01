#[ ] Оценка по баллам 0–100 → A/B/C/D/F; число вне диапазона → ошибка.

score = int(input("Введите число от 0 до 100: "))
# 20
if 0 <= score <= 100:
    if score <= 20:
        print(f"{score} > F")
    elif score <= 40:
        print(f"{score} > D")
    elif score <= 60:
        print(f"{score} > C")
    elif score <= 80:
        print(f"{score} > B")
    elif score <= 100:
        print(f"{score} > A")
else:
    print("ошибка")