from tkinter import *

wd = Tk()
wd.title("Event Handler")
wd.geometry("100x100")
def handle_kepress(event):
    print("Key pressed:", event.char)
    """Print the character associated to the key pressed."""
    print(event.char)

wd.bind("<Key>", handle_kepress)
def handle_click(event):
    print("\nThe button was clicked!")

button = Button(wd, text="Click me!")
button.pack()

button.bind("<Button-1>", handle_click)

wd.mainloop()