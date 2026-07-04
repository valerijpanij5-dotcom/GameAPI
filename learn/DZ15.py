from tkinter import *
window  = Tk()
window.title("Пральна машина")
window.geometry("240x320")
window.config(bg = "pink")
mode = Label(window, text = "Виберіть режим прання:", font = "Arial 16 bold italic", fg = "purple", bg = "pink")
mode.pack()
chose = input("Виберіть режим прання (1 - 30 градусів, 2 - 40 градусів, 3 - 60 градусів): ")
if chose == "1":
    mode1 = Label(window, text = "Ви обрали режим прання 30 градусів, прання триватиме 45 хвилин", font = "Arial 16 bold italic", fg = "purple", bg = "pink")
    mode1.pack()
elif chose == "2":
    mode2 = Label(window, text = "Ви обрали режим прання 40 градусів, прання триватиме 1 годину 20 хвилин", font = "Arial 16 bold italic", fg = "purple", bg = "pink")
    mode2.pack()
elif chose == "3":
    mode3 = Label(window, text = "Ви обрали режим прання 60 градусів, прання триватиме 1 годину 40 хвилин", font = "Arial 16 bold italic", fg = "purple", bg = "pink")
    mode3.pack()
else:
    error = Label(window, text = "Ви обрали неправильний режим прання", font = "Arial 16 bold italic", fg = "purple", bg = "pink")
    error.pack()
window.mainloop()