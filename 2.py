from tkinter import *
window = Tk()
for i in range(3):
    for j in range(3):
        frame = Frame(
            master=window,
            relief=RAISED,
            bd=5
        )
        frame.grid(row=i,column=j)
        label=Label(master = frame,text=f"row={i},column{j}")
        label.pack()
window.mainloop()
