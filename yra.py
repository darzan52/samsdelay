import random

zagadano= random.randint(1,100)
otvet=0
while otvet!=zagadano:
    otvet=int(input('угадай число от 1 до 100'))
    if otvet>zagadano:
        print('Больше!')
    elif otvet<zagadano:
        print('Меньше')
    else:
        print('ты угадал молодец!')