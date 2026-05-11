#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Варіант 10, Тищук І.С.
Завдання:
- Задати масив 24 цілих чисел
- Вивести масив на екран
- Задати ціле число a
- Порахувати кількість від'ємних елементів, модуль яких більший a 
  і додатних елементів масиву, які більше a
- Визначити, що більше: найбільший серед компонентів з додатними значеннями
  чи модуль найменшого серед компонентів з від'ємними значеннями
"""

# Масив з 24 цілих чисел
array = [15, -8, 23, -12, 7, -5, 19, -14, 3, -25, 11, -6,
         -17, 22, 4, -9, 13, -11, 8, -20, -2, 18, 6, -10]

# Значення a
a = 10

print("=" * 60)
print("ВАРІАНТ 10 - ЗАВДАННЯ З МАСИВАМИ")
print("=" * 60)

# Виведення масиву на екран
print("\nМасив (24 елементи):")
print(array)

print(f"\nЗначення a = {a}")

# 1. Лічильники для від'ємних та додатних елементів
count_negative = 0  # Від'ємні елементи, модуль > a
count_positive = 0  # Додатні елементи > a

# 2. Знайти максимум серед додатних та мінімум серед від'ємних
max_positive = None
min_negative = None

for num in array:
    # Розраховуємо для від'ємних елементів
    if num < 0:
        if abs(num) > a:
            count_negative += 1
        if min_negative is None or num < min_negative:
            min_negative = num
    
    # Розраховуємо для додатних елементів
    elif num > 0:
        if num > a:
            count_positive += 1
        if max_positive is None or num > max_positive:
            max_positive = num

# Виведення результатів
print("\n" + "=" * 60)
print("РЕЗУЛЬТАТИ:")
print("=" * 60)

print(f"\nКількість від'ємних елементів, модуль яких > {a}: {count_negative}")
print(f"Кількість додатних елементів, які > {a}: {count_positive}")
print(f"Всього елементів, що задовольняють умову: {count_negative + count_positive}")

print(f"\nМаксимум серед додатних значень: {max_positive}")
print(f"Мінімум серед від'ємних значень: {min_negative}")

if min_negative is not None:
    print(f"Модуль мінімуму від'ємних значень: {abs(min_negative)}")

# Порівняння
print("\n" + "-" * 60)
print("ПОРІВНЯННЯ:")
print("-" * 60)

if max_positive is not None and min_negative is not None:
    abs_min_negative = abs(min_negative)
    
    print(f"Максимум додатних: {max_positive}")
    print(f"Модуль мінімуму від'ємних: {abs_min_negative}")
    
    if max_positive > abs_min_negative:
        print(f"\n✓ ВІДПОВІДЬ: Максимум додатних ({max_positive}) БІЛЬШЕ")
        print(f"             за модуль мінімуму від'ємних ({abs_min_negative})")
    elif max_positive < abs_min_negative:
        print(f"\n✓ ВІДПОВІДЬ: Модуль мінімуму від'ємних ({abs_min_negative}) БІЛЬШЕ")
        print(f"             за максимум додатних ({max_positive})")
    else:
        print(f"\n✓ ВІДПОВІДЬ: Вони рівні: {max_positive}")
else:
    print("\nОшибка: Масив не містить як додатних, так і від'ємних значень")

print("\n" + "=" * 60)
