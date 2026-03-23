import random
characters = "abcdefghijklmnopqrstuvwxyz123456789"
length = int(input("Enter password length: "))
password = ""
for i in range(length):
    password = password + random.choice(characters)
print("Your password is:", password)
