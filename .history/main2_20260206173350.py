from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def topwin():

	top = Toplevel()
	top.geometry("180x100")
	top.title("toplevel")
	

	l2 = Label(top, text = "This is toplevel window",bg = "black", fg = "white")
	l2.pack()

	top.mainloop()

l = Label(root, text = "This is root window",bg = "black", fg = "white")
btn = Button(root, text = "Click here to open another window", command = topwin,bg= "blue", fg = "white")

l.pack()
btn.pack()
root.mainloop()

