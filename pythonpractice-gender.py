from tkinter import *

window = Tk()
window.title('Gender')
window.geometry('500x500')

gender = StringVar()

def change_text():
    my_label.config(text = gender.get())

my_label = Label(window, width = 50, height = 2, text = '')
my_label.grid(row = 0, column = 0)

my_button = Button(window, text = 'Submit', width = 20, command = change_text)
my_button.grid(row = 1, column = 0)

radio1 = Radiobutton(window, text = 'Male', variable = gender, value = 'Male')
radio1.grid(row = 2, column = 0, sticky = W)
radio1.select()

radio2 = Radiobutton(window, text = 'Female', variable = gender, value = 'Female')
radio2.grid(row = 3, column = 0, sticky = W)

window.mainloop()