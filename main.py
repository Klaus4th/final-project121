#import tkinter as tk
from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import font

root = Tk()

# Fahrenheit to Celsius conversion and
# number sorter
def make_pages_one_to_three():
    style1 = font.Font(family="Helvetica", size=20)
    style2 = font.Font(family="Helvetica", size=15)

    page1 = Frame(root)
    # parent window ^ (home)
    page2 = Frame(root)
    # c to f Calculator
    page3 = Frame(root)
    # c to f Calculator
    page1.grid(row=0, column=0, sticky="nsew")
    page2.grid(row=0, column=0, sticky="nsew")
    page3.grid(row=0, column=0, sticky="nsew")

    lb1 = Label(page1, text="Homepage", font=style1)
    lb2 = Label(page2, text="Celsius to Fahrenheit converter", font=style1)
    lb3 = Label(page3, text="Fahrenheit to Celsius converter", font=style1)

    lb1.pack(pady=10)
    lb2.pack(pady=10)
    lb3.pack(pady=10)
    # ---- button city V

    btn1 = Button(page1, text="Celsius to Fahrenheit converter", command=lambda: page2.tkraise(), font=style2)
    btn2 = Button(page1, text="Fahrenheit to Celsius converter", command=lambda: page3.tkraise(), font=style2)
    btn1.pack()
    btn2.pack()
    btn3 = Button(page2, text="go to Homepage", command=lambda: page1.tkraise(), font=style2)
    btn4 = Button(page3, text="go to Homepage", command=lambda: page1.tkraise(), font=style2)
    btn3.pack()
    btn4.pack()
    lbl2_1 = Label(page2, text="Please enter a temperature in Celsius to convert to Fahrenheit")
    lbl2_1.pack()
    lbl2_2 = Label(page2, text="Result Here")
    lbl2_2.pack()
    celsius_input = tk.DoubleVar(value=0)
    celsius_input_entry = ttk.Entry(page2, textvariable=celsius_input)
    celsius_input_entry.pack()
    calculate_btn1 = Button(page2, text="calculate",command=lambda: lbl2_2.config(
        text=f"{celsius_to_fahrenheit(float(celsius_input.get())):.1f}°F"))
    calculate_btn1.pack()

    lbl3_1 = Label(page3, text="Please enter a temperature in Fahrenheit to convert to Celsius")
    lbl3_1.pack()
    lbl3_2 = Label(page3, text="Result Here:")
    lbl3_2.pack()
    fahrenheit_input = tk.DoubleVar(value=0)
    celsius_input_entry = ttk.Entry(page3, textvariable=fahrenheit_input)
    celsius_input_entry.pack()
    calculate_btn2 = Button(page3, text="calculate",command=lambda: lbl3_2.config(
        text=f"{fahrenheit_to_celsius(float(fahrenheit_input.get())):.1f}°C"))
    calculate_btn2.pack()




    page1.tkraise()

    return [page1, page2, page3]

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32
def fahrenheit_to_celsius(fahrenheit):
    return ((-32 + fahrenheit)/(9/5))



# V this function is to be kept last as it will reference other functions
def initialize():
    pagelist = make_pages_one_to_three()
    page1 = pagelist[0]
    page2 = pagelist[1]
    page3 = pagelist[2]
    #Button(root, text="Quit", command=root.quit).pack()
    root.title("Calculator")
    root.geometry('600x600')
    #root.resizable(False, False)
    menu = Menu(root)
    item = Menu(menu)
    item.add_command(label='Home', command=lambda: page1.tkraise())
    menu.add_cascade(label='Help', menu=item)
    root.config(menu=menu)



initialize()
root.mainloop()
