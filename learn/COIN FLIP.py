from tkinter import*
from random import*


window = Tk()
window.title("COIN FLIP")
window.config(bg = "white")
eagle = PhotoImage(file = "c:\\Users\\PC\\Documents\\орел.gif")
tails = PhotoImage(file = "c:\\Users\\PC\\Documents\\решка.gif")
x = 0
y = 0
z = 0



# DEF'S

def f():
    global x,y,z
    m=randint(1,2)
    z = z + 1
    if m == 1:
        x = x + 1
        n.config(text= "Випав орел "+ str(x))
        n.pack()
        d.config(image = eagle)
        d.pack()
    else:
        y = y + 1
        v.config(text = "Випала решка " + str(y))
        v.pack()
        d.config(image = tails)
        d.pack()
    s.config(text = "Всього підкидань: " + str(z))
    s.pack()
        
    

#Connecting the button with the function

Button = Button (window, text = "Flip the coin", font = "{comic sans ms} 16 bold italic", bg= "white", fg = "purple", width = 20, command = f,)
Button.pack()


#Labels

n = Label (window,  font = "{comic sans ms} 16 bold italic", bg= "white",)
d = Label (window, font = "{comic sans ms} 16 bold italic", bg= "white",)
v = Label (window,  font = "{comic sans ms} 16 bold italic", bg= "white",)
s = Label (window,  font = "{comic sans ms} 16 bold italic", bg= "white",)

window.mainloop()

