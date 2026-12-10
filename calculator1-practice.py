from tkinter import *

window = Tk()
window.title("Calculator")
window.geometry("400x400")

a = Entry(window)
a.pack()

b = Entry(window)
b.pack()

operation = StringVar()
operation.set("+")

Radiobutton(window, text="+", variable=operation, value="+").pack()
Radiobutton(window, text="-", variable=operation, value="-").pack()
Radiobutton(window, text="*", variable=operation, value="*").pack()
Radiobutton(window, text="/", variable=operation, value="/").pack()

def calculate():
    x = int(a.get())
    y = int(b.get())

    if operation.get() == "+":
        result = x + y
    elif operation.get() == "-":
        result = x - y
    elif operation.get() == "*":
        result = x * y
    else:
        result = x / y

    answer.config(text=result)

answer = Label(window, text="Answer")
answer.pack()

Button(window, text="Calculate", command=calculate).pack()

window.mainloop()
