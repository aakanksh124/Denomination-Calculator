from tkinter import *
import tkinter

root = Tk()
root.title("Main window")
root.geometry("400x500")

def top1():
    top = Toplevel()
    top.title("Top level window")
    top.geometry("250x250")
    label2 = Label(top, text = "This is the top level window")
    label2.pack()

label1 = Label(text = "This is the root level window")
label1.pack()

button1 = Button(text = "click me", command = top1)
button1.pack()

root.mainloop()