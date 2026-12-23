from tkinter import *
win=Tk()
win.geometry("500x400")
l2=Label(win,text="Enter your quantity here",font=("arial",10,"bold"))
l1=Label(win,text="Enter your price here",font=("arial",10,"bold"))
l1.pack()
def shopping():
    price=int(e1.get())
    quanty=int(e2.get())
    sub=price*quanty
    print(sub)
    total=sub+sub*0.10
    print(total)
    l4.config(text=f"the subtotal is {sub}")
    l3.config(text=f"the  total is{total}")
e1=Entry(win)
e1.pack()
l2.pack()
e2=Entry(win)
e2.pack()
l1.pack()

b1=Button(win,text="calculate",command=shopping)
b1.pack()
l3=Label(win,text="Answer will apper here",font=("arial",10,"bold"))
l4=Label(win,text="the subtotla will apper here",font=("arial",10,"bold"))
l4.pack()
l3.pack()
win.mainloop()


