# [x] Минуты в часы: 125 → 2 ч 5 мин (операторы // и %).
minutes = int(input("Введите минуты: "))

hours = minutes // 60
minutes_leftover = minutes % 60

print(f"{minutes} > {hours} ч {minutes_leftover} мин")