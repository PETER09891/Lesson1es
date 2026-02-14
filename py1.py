from tkinter import *

window = Tk()

window.title("My First GUI")

window.geometry("400x400")

greeting = Label(text="Hello, World!",fg="blue",bg="yellow")

greeting.pack()

btn = Button(window, text="Click Me!", fg="red", bg="white")

btn.pack()

entry = Entry(window, width=30)

entry.pack()

window.mainloop()