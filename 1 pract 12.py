numbers_list = []
number = int(input("Введите число (>=1): "))

if number <= 1:
    print("Число меньше либо равно 1")
else:
    for i in range(1,number+1):
        if i % 2 != 0:
           numbers_list.append(i)

print(f"Список нечётных чисел вашего числа: {numbers_list}")