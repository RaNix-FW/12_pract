users = ['Admin','Guest','User','Bot']
print(f"Список который мы будем изменять: {users}\n")

# Замена User-а на Moderator
users.insert(2,'Moderator')
users.remove('User')
print(f"Мы изменили User на Moderator :{users}\n")

# Вместо Bot записывается SuperAdmin
users.insert(-1, 'SuperAdmin')
users.remove('Bot')

# В конец списка добавляется новый пользователь Newbie
print(f"Список в котором заменили Bot на SuperAdmin: {users}\n")

users.append('Newbie')
print(f"В конец списка добавился Newbie: {users}\n")

print(f"Итоговый список: {users}")