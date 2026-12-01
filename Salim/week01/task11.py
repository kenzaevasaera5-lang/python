# [x] Такси: посадка 5 000 сум + 2 000 за км; если ночь (час от 22 до 6) — ×1,5.

distance = int(input("Введите сколько километров дорога: "))
time = int(input("Введите час поездки (ночной тариф 1.5х с 22 вечера по 6 утра):"))
fixed_cost = 5000
cost_per_km = 2000
night_tariff = 1.5

if 0 <= time <= 23:
    if 6 <= time < 22:
        price = fixed_cost + distance * cost_per_km
    else:
        price = (fixed_cost + distance * cost_per_km) * night_tariff
    print(f"Цена поездки {price:g} сум")
else:
    print("Введено не верное время")