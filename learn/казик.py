from tkinter import* # type: ignore
from random import* # type: ignore
# WINDOW CREATION   
window = Tk()
window.title('лотерея')

b = PhotoImage(file = r"c:\Users\PC\Documents\jackpot.gif") 
s = 0
bal = 0

# DEF's

def f():
    global s, bal
    s = s + 1
    t1.config(text=f'спроба №{s}')
    t1.pack()

    bot1 = randint(1,3)
    bot2 = randint(1,3)
    bot3 = randint(1,3)

    if bot1 == bot2 == bot3:
        window.config(bg='green')
        t1.config(bg='green')
        t2.config(bg='green')
        t3.config(bg='green')
        t2.config(text=f'! Ви перемогли!\n Бот загадав цифри '+str(bot1)+str(bot2)+str(bot3))
        t2.pack()
        bal = bal + 1000
        t3.config(text=f'У вас на рахунку'+str(bal)+'$')
        t3.pack()

    # jackpot

    elif bal >= 3000:
        t3.config(text=f'Ви можете купити собі все що завгодно \n'+str(bal)+'$')
        t3.pack()
        

    # no jackpot

    else:
        window.config(bg='red')
        t1.config(bg='red')
        t2.config(bg='red')
        t3.config(bg='red')
        t2.config(text=f'Упс! Ви програли!\n Бот загадав цифри '+ str(bot1)+str(bot2)+str(bot3))
        t2.pack()
        bal = bal - 100
        t3.config(text=f'У вас на рахунку' +str(bal)+'$')
        t3.pack()

# MAIN BUTTON

c = Button(window, image=b, command=f)
c.pack()

t1 = Label(window, font=("Comic Sans MS", 16, "bold"))
t2 = Label(window, font=("Comic Sans MS", 16, "bold"))
t3 = Label(window, font=("Comic Sans MS", 16, "bold"))
t4 = Label(window, font=("Comic Sans MS", 16, "bold"))
t1.pack()

# show on screen

window.mainloop()
                
