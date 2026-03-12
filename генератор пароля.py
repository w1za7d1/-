import random

password = ""
words= "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

n = int(input("длительность пароля:"))

for i in range(n):
    z = random.choice(words)
    password += z

print(password)

