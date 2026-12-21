# ДЗ 4, задача 7 «Прирост по дням» (средняя)
# Задачник, задача 3.4.7: https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p7
#
# Спортсмен в первый день пробегает a км, а каждый следующий день на d км больше (d может быть отрицательным — тогда нагрузка снижается). Тренировочный период — n дней. Вводятся a, d и n. Выведите общий пробег в километрах в формате Всего: ... км. Значения подобраны так, что в течение периода пробег остаётся положительным. Задайте диапазон километров за день через range() с шагом d.
#
# Подсказка: Граница диапазона должна оказаться за последним нужным значением: a + n * d. Это работает и для отрицательного шага. Шаг d не равен нулю.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   5
#   2
#   4
# Вывод:
#   Всего: 32 км
#
# Пример 2
# Ввод:
#   20
#   -3
#   5
# Вывод:
#   Всего: 70 км
#
# Пример 3
# Ввод:
#   8
#   4
#   1
# Вывод:
#   Всего: 8 км

# Решение
first_day_distance = int(input())
daily_increment = int(input())
training_days = int(input())

last_day_distance = first_day_distance + daily_increment * (training_days - 1)
stop_value = last_day_distance + (1 if daily_increment >= 0 else -1)

daily_distances = range(first_day_distance, stop_value, daily_increment)
total_distance = sum(daily_distances)

print(f"Всего: {total_distance} км")
