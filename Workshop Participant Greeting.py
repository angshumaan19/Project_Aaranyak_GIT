from tkinter import *
from datetime import date

window = Tk()

window.title("Workshop Participant Greeting")
window.geometry("400x500")
heading = Label(text="Workshop Welcome Desk",fg="white",bg="#072F5F",height=1,width=300)
name_label = Label(text="participant name ",bg="#FF9900")
name_entry = Entry()
def display_Welcome():
    name = name_entry.get()
    text_box.delete(1.0, END)
    greeting = "Hello "+name+"!\n"
    message = "Welcome to the workshop!\n"
    workshop_date = "Date: " + str(date.today())
    text_box.insert(END, greeting)    
    text_box.insert(END, message)
    text_box.insert(END, workshop_date)

text_box = Text(height=4,width=40)
welcome_button = Button(text="Check in",command=display_Welcome,height=1,bg="#1261A0",fg="white")

heading.pack()
name_label.pack()
name_entry.pack()
welcome_button.pack()
text_box.pack()

window.mainloop()