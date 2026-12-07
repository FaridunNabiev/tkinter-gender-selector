from tkinter import *

window = Tk()
window.title()
window.geometry('300x300')

rad1 = Radiobutton(window, text='First choice', value = 1)
rad2 = Radiobutton(window, text='Second choice', value = 2)
rad3 = Radiobutton(window, text='Third choice', value = 3)

rad1.grid(column = 0,  row = 0)
rad2.grid(column = 1, row = 0)
rad3.grid(column = 2, row = 0)
window.mainloop()