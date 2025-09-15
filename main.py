import random

character = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud = int(input("Introduce la longitud de su password: \n")) 

password = ""

for i in range(longitud):
    password += random.choice(character)

print("Tu password es:",password)
