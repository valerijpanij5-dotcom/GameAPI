from random import*
rainbow = randint(1,7)
color = int(input('оберіть колір радуги: \n 1)Червоний \n 2)Помаранчевий \n 3)Жовтий \n 4)Зелений \n 5)Блакитний \n 6)Синій \n 7)Фіолетовий\n ваш вибір :' ))
if color == rainbow:
    print(' ви вгадали))',rainbow)
else:
    print(' ви не вгадали((')
if rainbow ==1:
    print('це був червоний')
elif rainbow == 2:
    print('це був помаранчевий')
elif rainbow == 3:
    print('це був жовтий')
elif rainbow == 4:
    print('це був зелений')
elif rainbow == 5:
    print('це був блакитний')
elif rainbow == 6:
    print('це був синій')
elif rainbow == 7:
    print('це був фіолетовий')