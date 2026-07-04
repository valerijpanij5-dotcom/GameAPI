from tkinter import * # type: ignore
from random import* # type: ignore

# Main window

window = Tk()
window.title('камінь ножниці папір')
window.config(bg='white')
k1 = PhotoImage(file ='c:\\Users\\PC\\Documents\\камінь.gif')
k2 = PhotoImage(file ='c:\\Users\\PC\\Documents\\ножниці.gif')
k3 = PhotoImage(file= 'c:\\Users\\PC\\Documents\\папір.gif' )

# Def's

def f1():
    c.config(bg = 'blue')
    v.config(bg = 'white')
    d.config(bg = 'white')

    t1.config(text='Bи обрали камінь')
    t1.pack()
    t2.config(image=k1)
    t2.pack()
    bot = randint(1,3)
    if bot == 1:
        t3.config(text='бот обрав камінь')
        t3.pack()
        t4.config(image=k1)
        t4.pack()
        t5.config(text= 'нічия')
        t5.pack()
        t1.config(bg='yellow')
        t2.config(bg='yellow')
        t3.config(bg='yellow')

    elif bot == 2:
        t3.config(text='бот обрав ножниці')
        t3.pack()
        t4.config(image=k2)
        t4.pack()
        t5.config(text='Ви перемогли ')
        t5.pack()
        t1.config(bg='green')
        t2.config(bg='green')
        t3.config(bg='green')


    elif bot == 3:
        t3.config(text='бот обрав папір')
        t3.pack()
        t4.config(image=k3)
        t4.pack()
        t5.config(text='ви програли')
        t5.pack()
        t1.config(bg='red')
        t2.config(bg='red')
        t3.config(bg='red')




def f2():
    c.config(bg = 'white')
    v.config(bg = 'blue')
    d.config(bg = 'white')

    t1.config(text='ви обрали ножниці')
    t1.pack()
    t2.config(image=k2)
    t2.pack()
    bot = randint(1, 3)
    if bot == 1:
        t3.config(text='бот обрав камінь')
        t3.pack()
        t4.config(image=k1)
        t4.pack()
        t5.config(text='Ви програли')
        t5.pack()
        t1.config(bg='red')
        t2.config(bg='red')
        t3.config(bg='red')

    elif bot == 2:
        t3.config(text='бот обрав ножниці')
        t3.pack()
        t4.config(image=k2)
        t4.pack()
        t5.config(text='нічия')
        t5.pack()
        t1.config(bg='yellow')
        t2.config(bg='yellow')
        t3.config(bg='yellow')

    elif bot == 3:
        t3.config(text='бот обрав папір')
        t3.pack()
        t4.config(image=k3)
        t4.pack()
        t5.config(text='ви виграли')
        t5.pack()
        t1.config(bg='green')
        t2.config(bg='green')
        t3.config(bg='green')



def f3():
    c.config(bg = 'white')
    v.config(bg = 'white')
    d.config(bg = 'blue')

    t1.config(text='ви обрали папір')
    t1.pack()
    t2.config(image=k3)
    t2.pack()
    bot = randint(1, 3)
    if bot == 1:
        t3.config(text='бот обрав камінь')
        t3.pack()
        t4.config(image=k1)
        t4.pack()
        t5.config(text='Ви виграли ')
        t5.pack()
        t1.config(bg='green')
        t2.config(bg='green')
        t3.config(bg='green')

    elif bot == 2:
        t3.config(text='бот обрав ножниці')
        t3.pack()
        t4.config(image=k2)
        t4.pack()
        t5.config(text='ви програли ')
        t5.pack()
        t1.config(bg='red')
        t2.config(bg='red')
        t3.config(bg='red')

    elif bot == 3:
        t3.config(text='бот обрав папір')
        t3.pack()
        t4.config(image=k3)
        t4.pack()
        t5.config(text='нічия')
        t5.pack()
        t1.config(bg='yellow')
        t2.config(bg='yellow')
        t3.config(bg='yellow')


# Front and buttons

b = Label (window, text = 'Оберіть дію!', font = '{comic sans MS} 16 bold', bg = 'white', width = 20)
b.pack()

c = Button (window, text = 'Камінь', font = '{comic sans MS} 16 bold', bg = 'white', width = 20 , command = f1)
c.pack()

v = Button (window, text = 'Ножниці', font = '{comic sans MS} 16 bold', bg = 'white', width = 20, command = f2)
v.pack()

d = Button (window, text = 'Папір', font = '{comic sans MS} 16 bold', bg = 'white', width = 20 , command = f3)
d.pack()

# Text

t1 = Label(window, font = '{comic sans MS} 16 bold', bg = 'white')
t2 = Label(window, font = '{comic sans MS} 16 bold', bg = 'white')
t3 = Label(window, font = '{comic sans MS} 16 bold', bg = 'white')
t4 = Label(window, font = '{comic sans MS} 16 bold', bg = 'white')
t5 = Label(window, font = '{comic sans MS} 16 bold', bg = 'white')

# Show on screen

window.mainloop()
