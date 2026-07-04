from tkinter import *
from turtle import *
a = Tk()
a.title("Rainbow with FK TURTLE")

def f1():
    k1.config(text = "Червоний")

k1 = Button(a, font = "Arial 16 bold", bg = "red", width = 20, command = f1)
k1.pack()
def f2():
    k2.config(text='помаранчевий')

k2 = Button(a, font = "Arial 16 bold", bg = "orange", width = 20, command = f2)
k2.pack()
def f3():
    k3.config(text='жовтий')


k3 = Button(a, font = "Arial 16 bold", bg = "yellow", width = 20 , command= f3)
k3.pack()

def f4():
    k4.config(text='зелений')
k4 = Button(a, font = "Arial 16 bold", bg = "green", width = 20, command=f4)
k4.pack()

def f5():
    k5.config(text='голубий')
k5 = Button(a, font = "Arial 16 bold", bg = "aqua", width = 20, command=f5)
k5.pack()

def f6():
    k6.config(text='синій')
k6 = Button(a, font = "Arial 16 bold", bg = "blue", width = 20, command=f6)
k6.pack()

def f7():
    k7.config(text='фіолетовий')
k7 = Button(a, font = "Arial 16 bold", bg = "purple", width = 20, command=f7)
k7.pack()

def f8():
    k8.config(text='FK TURTLE')
    shape("turtle")
    pencolor('green')
    pensize(5)
    speed(10)

    fillcolor('green')
    begin_fill()
    left(90)
    forward(100)
    right(90)
    forward(100)
    right(90)
    forward(300)
    left(90)
    forward(50)
    left(90)
    forward(200)
    right(90)
    forward(150)
    right(90)
    forward(200)
    left(90)
    forward(50)
    left(90)
    forward(100)
    right(90)
    forward(100)
    right(90)
    forward(100)
    left(90)
    forward(100)
    right(90)
    forward(50)
    right(90)
    forward(120)
    right(90)
    forward(100)
    left(90)
    forward(50)
    left(90)
    forward(100)
    right(90)
    forward(120)
    right(90)
    forward(170)
    left(90)
    forward(50)
    left(90)
    forward(170)
    right(90)
    forward(150)
    right(90)
    forward(170)
    left(90)
    forward(60)
    right(90)
    forward(100)
    left(90)
    end_fill()

    pensize(3)
    pencolor('black')
    forward(50)
    backward(25)
    right(45)
    forward(35)
    backward(35)
    left(90)
    forward(35)
    backward(35)
    right(45)
    up()
    right(90)
    forward(50)
    right(90)
    forward(45)
    down()
    pencolor('white')
    fillcolor('white')
    begin_fill()
    circle(10)
    end_fill()
    up()
    forward(30)


    
    

k8 = Button(a, font = "Arial 16 bold", bg = "grey", width = 20, command=f8)
k8.pack()

a.mainloop()