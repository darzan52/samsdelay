import random

zagadano= random.randint(10,1000)
otvet=0
while otvet!=zagadano:
    otvet=int(input('угадай число от 10 до 1000'))
    if otvet>zagadano:
        print('Больше')
    elif otvet<zagadano:
        print('Меньше')
    else:
        print('ты угадал молодец')