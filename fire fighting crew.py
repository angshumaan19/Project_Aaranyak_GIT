from tkinter import *
from datetime import date

window = Tk()
window.title("firefighting crew invitation")
window.geometry("400x500")
window_title = Label(text="firefighting invitation",fg="Yellow",bg="Red",height=1,width=300)
firefighter = Label(text="firefighter name :",bg="yellow",fg="Red")
firefighter_entry = Entry(bg="yellow",fg="Red")
firefighter_age = Label(text="firefighter age :",bg="Red",fg="Yellow")
firefighter_age_entry = Entry(bg="Red",fg="Yellow")
def display_invitation():
    name = firefighter_entry.get()
    text_box.delete(1.0, END)
    greeting = "Hello "+name+"!\n"
    message = "You are invited to join the firefighting crew!\n"
    invitation_date = "your joining date: " + str(date.today())+"\n"
    extra_message = "we saved your join date succesfully! hooray!"
    text_box.insert(END, greeting)    
    text_box.insert(END, message)
    text_box.insert(END, invitation_date)
    text_box.insert(END, extra_message)
    

def display_age():
    extra_message2 = "\nNow lets cover your age up."
    text_box.insert(END, extra_message2)
    if firefighter_age_entry.get().isdigit():
        age = int(firefighter_age_entry.get())
        if age >= 18 and age <= 50:
            text_box.delete(1.0, END)
            text_box.insert(END, extra_message2)
            text_box.insert(END, "Age : " + str(age))
            text_box.insert(END, "You are eligible to join the firefighting crew!")
        else:
            text_box.delete(1.0, END)
            text_box.insert(END, extra_message2)
            text_box.insert(END, "Age : " + str(age))
            text_box.insert(END, "Sorry, you must be at least 18 years old to join the firefighting crew or lesser than 50 to join the crew :(.")
    else:
        text_box.insert(END, "\nPlease enter a valid age.")
text_box = Text(height=7,width=60,bg="yellow",fg="Red")
invitation_button = Button(text="send invitation",command=display_invitation,height=1,bg="Yellow",fg="Red")
age_button = Button(text="check in age",command=display_age,height=1,bg="Red",fg="yellow")

window_title.pack()
firefighter.pack()
firefighter_entry.pack()
firefighter_age.pack()
firefighter_age_entry.pack()
invitation_button.pack()
age_button.pack()
text_box.pack()

window.mainloop()