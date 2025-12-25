data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

#копирование существуещего списка в новые списки
first_data = data.copy()
second_data = data.copy()
third_data = data.copy()
fourth_data = data.copy()

#действия с списками
del first_data[3:10]
del second_data[0:7]
third_data.reverse()
del fourth_data[::2]

#вывод (я сделал через \n вывод, чтобы код не выглядел слишком нагруженным)
print(f"{first_data} \n {second_data} \n {third_data} \n {fourth_data}")