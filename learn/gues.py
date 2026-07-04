from random import *
bot=randint(1,10)
a=int(input("введіть число від 1 до 10: "))
if a == bot:
    print('Ви вгадали число')
else:

    if a> bot:
        print("введіть число менше")
    elif a<bot:
        print('введіть число більше')

    a=int(input("введіть число від 1 до 10"))
    if a==bot:
        print('GJ!, ви вгадали',bot)
    else:
        print('try again, number is : ',bot)