import random

rand_num = [random.randint(1,10) for i in range(5)]

print(f"Исходный список: {rand_num}")

min_num = min(rand_num)
rand_num[0], rand_num[min_num] = rand_num[min_num], rand_num[0]

print(f"Изменённый список: {rand_num}")