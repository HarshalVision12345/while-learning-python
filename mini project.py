# GUESS THE NUMBER GAME ------------------------------------------------>
# import random 
# target = random.randint(1,100)

# while True :
#     userGuess = input("Guess the target number OR quit(Q) :- ")
#     if(userGuess == 'Q'):
#         break
#     userGuess = int(userGuess)
#     if(userGuess == target):
#         print("you guess correct number congratualations ....!")
#         break 
#     elif(userGuess < target ):
#         print("You guess too small number . Please try bigger number : ")
#     else :
#         print("You guess too big number . Please try smaller number : ")

# print("_______GAME OVER_______")


#RANDOM PASSWORD GENERATOR ------------------------------------------------->
import random 
import string
pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation
password = ""
for i in range(pass_len):
    password += random.choice(charValues)
print("your password is :- ",password)


#finance_application :----------------------------------------
# from tkinter import * 
# import tkinter.font as tfont
# t = Tk()
# t.geometry("500x600")
# t.resizable(0,0)
# fontStyle = tfont.Font(family = "Impact",size = 15) # GLOBAL VARAIBLE
# def home() :
#     f0 = Frame(bg="blue")
#     f0.place(x=0,y=0,width=600,height=600)

#     u0 = Label(f0, text="WELCOME TO FINANCE APPLICATION" ,fg="white",bg="black",font = fontStyle)
#     u0.place(x=110,y=50)

#     b0 = Button(f0,text="SIGN UP",command = signup)
#     b0.place(x=140,y=150,width=110,height=40)

#     b1 = Button(f0,text="SIGN IN",command=sign_in)
#     b1.place(x=300,y=150,width=110,height=40)

# def signup() :
#     f1 = Frame(bg="blue")
#     f1.place(x=0,y=0,width=500,height=600)
    
#     u1 = Label(f1, text="WELCOME TO FINANCE APPLICATION" ,fg="white",bg="black",font = fontStyle)
#     u1.place(x=90,y=50)

#     b2 = Button(f1,text ="HOME",command=home)
#     b2.place(x=0,y=0,width=110,height=40)

#     u2 = Label(f1,text="enter your name :",fg="white",bg="blue",font=("impact",10))
#     u2.place(x=150,y=130)

#     e0 = Entry(f1,font=("impact",10))
#     e0.place(x=250,y=130,width=120)

#     u3 = Label(f1,text="contact no. :",fg="white",bg="blue",font=("impact",10))
#     u3.place(x=150,y=170)

#     e1 = Entry(f1,font=("impact",10))
#     e1.place(x=250,y=170,width=120)

#     u4 = Label(f1,text="enter your age :",fg="white",bg="blue",font=("impact",10))
#     u4.place(x=150,y=210)

#     e2 = Entry(f1,font=("impact",10))
#     e2.place(x=250,y=210,width=120)

#     u5 = Label(f1,text="create password :",fg="white",bg="blue",font=("impact",10))
#     u5.place(x=150,y=250)

#     e5 = Entry(f1,font=("impact",10),show="*")
#     e5.place(x=250,y=250,width=120)

#     b3 = Button(f1,text="SIGN UP")
#     b3.place(x=200,y=290,width=100,height=40)
# def sign_in() :
#     f2 = Frame(bg="blue")
#     f2.place(x=0,y=0,width=500,height=600)

#     u5 = Label(f2,text="WELCOME BACK, LOGIN HERE",fg="white",bg="black",font = fontStyle)
#     u5.place(x=130,y=50)

#     u6 = Label(f2,text="ENTER YOUR USER NAME :",fg="white",bg="blue",font = ("impact",10))
#     u6.place(x=120,y=130)

#     e3 = Entry(f2,font=("impact",10))
#     e3.place(x=250,y=130)

#     u7 = Label(f2,text="CREATE YOUR PASSWORD :",fg="white",bg="BLUE",font = ("impact",10))
#     u7.place(x=120,y=170)

#     e4 = Entry(f2,font=("impact",10),show="*")
#     e4.place(x=260,y=170)

#     b4 = Button(f2,text="SIGN IN")
#     b4.place(x=200,y=270,width=100,height=40)

#     b5 = Button(f2,text ="HOME",command=home)
#     b5.place(x=0,y=0,width=110,height=40)
# home()
# t.mainloop()