from tkinter import *

root = Tk()
root.title("Simple GUI")
root.geometry("400x300")

def topwindow():
    top = Toplevel()
    top.title("TOP WIN")
    top.geometry("200x100")

    l2 = Label(top, text="This is a Top Level Window")
    l2.pack()

    top.mainloop()

l = Label(root, text="This is the main window")

btn = Button(root, text="Open Top Level Window", command=topwindow)    

l.pack()
btn.pack()

root.mainloop()