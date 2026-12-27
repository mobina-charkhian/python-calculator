
from tkinter import *

window = Tk()

window.title('mobinas mashin hesab')
window.geometry('600x600')
window.maxsize(1000, 1000)
window.minsize(200, 200)

# label

label = Label(window, text='in to box enter the 2 numbers and choice amaliat:')
label.pack()

label2 = Label(window, text='      ')
label2.place(x=250, y=70)

# input

input = Entry()
input.pack()

input2 = Entry()
input2.pack()

# jam

def jam():
    label2.config(text=f'حاصل جمع برابر : {int(input.get()) + int(input2.get())}')

jam = Button(window, text='جمع', bg='yellow', command=jam)
jam.place(x=250, y=200)

# tafrigh

def tafrigh():
    try:
        label2.config(text=f'حاصل تفریق برابر : {int(input.get()) - int(input2.get())}')
    except ValueError:
        label2.config(text='حرف وارد کردی فقط عدد وارد کن')

tafrig = Button(window, text='تفریق', bg='yellow', command=tafrigh)
tafrig.place(x=250, y=350)

# taghsim

def tagh():
    try:
        num1 = int(input.get())
        num2 = int(input2.get())

        if num2 == 0:
            label2.config(text='تقسیم بر صفر امکان پذیر نیست')
        else:
            label2.config(text=f'حاصل تقسیم برابر است با : {num1 / num2}')

    except ValueError:
        label2.config(text='لطفاً فقط عدد وارد کنید')

tagh = Button(window, text='تقسیم', bg='yellow', command=tagh)
tagh.place(x=250, y=250)

# zarb

def zarb():
    label2.config(text=f'حاصل ضرب برابر است با : {int(input.get()) * int(input2.get())}')

zarb = Button(window, text='ضرب', bg='yellow', command=zarb)
zarb.place(x=250, y=300)

# focus get

def add_1():
    if window.focus_get() == input2:
        input2.insert(END, '1')
    else:
        input.insert(END, '1')

n1 = Button(text="  1  ", command=add_1)
n1.place(x=100, y=200)


def add2():
    if window.focus_get() == input:
        input.insert(END, '2')
    else:
        input2.insert(END, '2')

n2 = Button(text='  2  ', command=add2)
n2.place(x=150, y=200)


def add3():
    if window.focus_get() == input:
        input.insert(END, '3')
    else:
        input2.insert(END, '3')

n3 = Button(text='  3  ', command=add3)
n3.place(x=200, y=200)


def add4():
    if window.focus_get() == input:
        input.insert(END, '4')
    else:
        input2.insert(END, '4')

n4 = Button(text="  4  ", command=add4)
n4.place(x=100, y=250)


def add5():
    if window.focus_get() == input:
        input.insert(END, '5')
    else:
        input2.insert(END, '5')

n5 = Button(text='  5  ', command=add5)
n5.place(x=150, y=250)


def add6():
    if window.focus_get() == input:
        input.insert(END, '6')
    else:
        input2.insert(END, '6')

n6 = Button(text='  6  ', command=add6)
n6.place(x=200, y=250)


def add7():
    if window.focus_get() == input:
        input.insert(END, '7')
    else:
        input2.insert(END, '7')

n7 = Button(text='  7  ', command=add7)
n7.place(x=100, y=300)


def add8():
    if window.focus_get() == input:
        input.insert(END, '8')
    else:
        input2.insert(END, '8')

n8 = Button(text='  8  ', command=add8)
n8.place(x=150, y=300)


def add9():
    if window.focus_get() == input:
        input.insert(END, '9')
    else:
        input2.insert(END, '9')

n9 = Button(text='  9  ', command=add9)
n9.place(x=200, y=300)


def add0():
    if window.focus_get() == input:
        input.insert(END, '0')
    else:
        input2.insert(END, '0')

n0 = Button(text='  0  ', command=add0)
n0.place(x=100, y=350)

window.mainloop()
