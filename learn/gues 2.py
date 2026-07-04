from random import*
bot = randint(1,3)
a = int(input("оберіть колір світлофору\n червоний\n жовтий \n зелений\n ваш вибір: "))
if bot == a:
    print('ви вгадали колір')
else:
    print('ви не вгадали')
if bot == 1:
    print('бот загадав червоний')
elif bot == 2:
    print('бот загадав жовтий')
elif bot == 3:
    print('бот загадав зелений')