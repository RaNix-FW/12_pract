word = input("Введите слово которое нужно разложить на буквы: ")

letters = list(word)

reversed_letters = letters[::-1]

if letters == reversed_letters:
    print("Это палиндром")
else:
    print("Это не палиндром")