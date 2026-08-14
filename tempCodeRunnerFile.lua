from tkinter import * 
import tkinter.font as tfont
t = Tk()
t.geometry("500x600")
t.resizable(0,0)
fontStyle = tfont.Font(family = "Impact",size = 15) #global variable
def home() :
    f0 = Frame(bg="blue")
    f0.place(x=0,y=0,width=500,height=600)

    u0 = Label(f0, text="WELCOME TO FINANCE APPLICATION" ,fg="white",bg="black",font = fontStyle)
    u0.place(x=90,y=50)

    b0 = Button(f0,text="SIGN UP",command = signup)
    b0.place(x=140,y=150,width=110,height=40)

    b1 = Button(f0,text="SIGN IN")
    b1.place(x=300,y=150,width=110,height=40)

def signup() :
    f1 = Frame(bg="blue")
    f1.place(x=0,y=0,width=500,height=600)
    
    u1 = Label(f1, text="WELCOME TO FINANCE APPLICATION" ,fg="white",bg="black",font = fontStyle)
    u1.place(x=90,y=50)

    b2 = Button(f1,text ="HOME",command=home)
    b2.place(x=0,y=0,width=110,height=40)

home()
t.mainloop()