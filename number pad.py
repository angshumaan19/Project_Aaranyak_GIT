from tkinter import *

wd = Tk()
wd.title("Number Pad")
wd.geometry("250x300")
nums = [[9,8,7],[6,5,4],[3,2,1],["#",0,"*"]]
for i in range(4):
    wd.columnconfigure(i, weight=1,minsize = 75)
    wd.rowconfigure(i, weight=1,minsize = 50)
    for j in range(0,3):
        frame = Frame(master=wd, relief=SUNKEN, borderwidth=1)
        frame.grid(row=i, column=j)
        label = Label(master=frame, text=nums[i][j],bg="#d0efff")
        label.pack(padx=3, pady=3)

wd.mainloop()