import random

player=['rock','paper','scissors']
print('rock paper scissors game')


while True:
    user=input('your choise:')
    if user=='exit':
        print('game is over')
        break
    if user not in player:
        print('wrong input!')
        continue
    pc=random.choice(player)
    print('pc choise',pc)

    if user==pc:
        print('equal!')
    elif(user=='rock' and pc=='scissors') or (user=='paper' and pc=='rock') or (user=='scissors' and pc=='paper'):
        print('yoy won!')
    else:
        print('pc won')    