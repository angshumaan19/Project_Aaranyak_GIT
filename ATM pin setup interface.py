from tkinter import *

root = Tk()

root.title("ATM pin setup interface")
root.geometry("400x500")

details_frame = Frame(master=root,height=150,width=360,bg="#d0eFFF")
name_label = Label(details_frame,text="Account name",bg="#3895D3",fg="white",width=14)
pin_label = Label(details_frame,text="Create pin",bg="#3895D3",fg="#ffffff",width=14)

name_entry = Entry(details_frame)
pin_entry = Entry(details_frame)

def confirm_pin():
    account_name = name_entry.get()
    pin = pin_entry.get()
    messagebox.delete(1.0,END)

    if account_name == "" or pin == "":
        messagebox.insert(END, "Please enter the account name and pin")

    else:
        message = "hello "+account_name+"!"+"\nYour account has been created successfully!"
        messagebox.insert(END,message)

keypad_frame = Frame(master=root,relief=SUNKEN,borderwidth=2)
numbers = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
    ["clear",0,"enter"]
]

for i in range(4):
    keypad_frame.rowconfigure(i,weight=1,minsize=40)
    for j in range(3):
        keypad_frame.columnconfigure(i,weight=1,minsize=70)

        cell = Frame(master=keypad_frame,relief=RAISED,borderwidth=1)

        cell.grid(row=i,column=j,sticky="nsew")

        number_label= Label(master=cell,text=numbers[i][j],bg="#d0efff")

        number_label.pack(padx=8,pady=8)

confirm_button = Button(root,text="set ATM pin",command=confirm_pin,bg="red",fg="white")
messagebox = Text(root,height=5,width=42,bg="#BEBEBE",fg="black")

details_frame.place(x=20,y=10)
name_label.place(x=15,y=25)
name_entry.place(x=155,y=25)
pin_label.place(x=15,y=85)
pin_entry.place(x=155,y=85)
keypad_frame.place(x=85,y=180)
confirm_button.place(x=145,y=370)
messagebox.place(x=25,y=410)

root.mainloop()