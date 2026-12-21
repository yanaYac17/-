# 1. Список покупок
shop = ["хлеб", "молоко", "яйца"]
shop.append("сыр")
shop.insert(0, "вода")
shop.remove("молоко")
print("Задача 1:", shop, "длина:", len(shop))

# 2. Средний балл
grades = [5, 4, 3, 5, 5, 4, 2]
s = 0
n = 0
for g in grades:
    s += g
    n += 1
print(f"Задача 2: сумма = {s}, средний = {s / n:.2f}")


# 3. Максимум вручную
nums = [17, -4, 32, 8, 32, 0, 15]
mx = nums[0]
idx = 0
for i in range(len(nums)):
    if nums[i] > mx:
        mx = nums[i]
        idx = i
print("Задача 3: макс =", mx, "индекс =", idx)


# 4. Только чётные
arr = [3, 8, 15, 22, 7, 10, 0, 41]
evens = []
for x in arr:
    if x % 2 == 0:
        evens.append(x)
print("Задача 4:", evens, "кол-во:", len(evens))


# 5. Циклический сдвиг вправо на 1
a = [1, 2, 3, 4]
new_a = [a[-1]]
for i in range(len(a) - 1):
    new_a.append(a[i])
print("Задача 5 (новый):", new_a)

last = a[-1]
for i in range(len(a) - 1, 0, -1):
    a[i] = a[i - 1]
a[0] = last
print("Задача 5 (на месте):", a)


# 6. Проверка сортировки
for lst in ([1, 3, 3, 7, 9], [2, 5, 4, 8], [6]):
    ok = True
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            ok = False
            break
    if ok:
        print("Задача 6:", lst, "-> Отсортирован")
    else:
        print("Задача 6:", lst, "-> Не отсортирован")