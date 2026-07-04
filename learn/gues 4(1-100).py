from random import *
bot=randint(1,100)
a=int(input("введіть число від 1 до 100: "))
s=7
while a!=bot:
    print('у вас залишилося ', s,'спроб')
    if a>bot:
        print('введіть число меньше')
    elif a<bot:
        print('введіть число більше')
    a = int(input("введіть число від 1 до 100: "))
    s = s-1
    if s==0:
        break
if a==bot:
    print('Ура! ви вгадали',bot)
else:
    print('Ви не вгадали число',bot)