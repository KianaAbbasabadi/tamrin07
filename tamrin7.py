from tkinter import *
import tkinter.ttk as ttk
from PIL import Image , ImageTk
import re



window=Tk()
window.title("plate")
window.geometry("900x300")

img=Image.open('plate.jpg')
img=ImageTk.PhotoImage(img)

my_label=Label(window , image=img)
my_label.place(x=20 , y=20)

#part1
part1=StringVar(value="12")
Entry(window , textvariable=part1 , width=2 , font=("B Traffic" , 100)).place(x=150 , y=95)
#part2
part2=StringVar(value="ب")
Entry(window , textvariable=part2,width=2, font=("B Traffic" , 100)).place(x=377 , y=95)
#part3
part3=StringVar(value="345")
Entry(window , textvariable=part3 , width=4, font=("B Traffic" , 100)).place(x=600 , y=95)
#part4
part4=StringVar(value="11")
Entry(window , textvariable=part4 , width=2, font=("B Traffic" , 100)).place(x=1000 , y=95)

def plate_generator(part1 , part2 , part3 , part4):
    return  f"{part1}{part2}{part3}-iran{part4}"


def plate_validator(plate):

    return bool(re.match(r"^\d{2}\w\d{3}-iran\d{2}$" , plate , re.I))

plate=plate_generator(part1 , part2 , part3 , part4)
print(plate_validator(plate))
window.mainloop()