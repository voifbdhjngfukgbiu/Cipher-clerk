lang = input("Выбирите язык - Ru/En: ")
message = input("Введите сообщение: ").lower()
cipher = []
ALPHABET_RU = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
ALPHABET_EN = "abcdefghijklmnopqrstuvwxyz"
if lang == "Ru":
    alphabet = ALPHABET_RU
elif lang == "En":
    alphabet = ALPHABET_EN
else:
    print("Язык не распознан завершаем программу!")
    exit()
step = int(input("Введите шаг сдвига: "))
for letter in message:
    index = alphabet.find(letter)+step
    print(index)
    cipher.append(index)
print(cipher)
result = ''
for number in cipher:
    result += alphabet[number-step]
print(result)


    



