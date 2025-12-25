marks = [5,4,3,5,2,5,4,3,5,5]
print(f"{marks}\n")

count_five = 0
count_two = 0
for mark_five in marks:
    if mark_five == 5:
        count_five += 1
    elif mark_five == 2:
        count_two += 1

print(f"Количество пятёрок в списке: {count_five}\n")
print(f"Количество двоек в списке: {count_two}")