import random

p = "abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
a = int(input('Введите число:'))
t = ""
for i in range(a):
    t += random.choice(p)
print(t)
