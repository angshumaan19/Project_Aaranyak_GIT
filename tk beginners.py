from tkinter import *
from datetime import date

window = Tk()

window.title("getting started with widgets")
window.geometry("400x500")

window.mainloop()

lbl = Label(text="Hey There!",fg="blue",bg="yellow",height=1,width=300)

name_lbl = Label(text="Full name",bg = "white")
name_entry = Entry()

def display():
    name = name_entry.get()
    global message
    message = "Welcome to the application! \nToday's date is: "
    greet = "Hello " + name + "!\n"

    text_box.insert(END,greet) 
    text_box.insert(END,message)
    text_box.insert(END,date.today())

text_box = Text(height=3)

btn = Button(text="begin",command=display,height=1,bg="#1261a0",fg="#000000")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()