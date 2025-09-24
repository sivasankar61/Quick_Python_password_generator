import random 
chars = " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+= -[]{}/"
length = int(input("enter length:"))
password= ""

for a in range(length):
    password+= random.choice(chars)
print(password)    