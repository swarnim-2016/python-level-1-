from tkinter import*


win=Tk()
win.geometry("500x400")
win.title("intro")
def give():
    n1=int(e1.get())
    n2=int(e2.get())
    sim=n1+n2
    print(sim)
    l3.config(text=f"{n1}+{n2}={sim}")
def su():
    n1=int(e1.get())
    n2=int(e2.get())
    i=n1-n2
    print(i)
    l3.config(text=f"the difference of {n1}-{n2} is {i}")
def m ():
    n1=int(e1.get())
    n2=int(e2.get())
    p=n1*n2
    print(p)
    l3.config(text=f"{n1}x{n2}={p}")
def mode():
    n1=int(e1.get())
    n2=int(e2.get())
    e=n1%n2 
    print(e)
    l3.config(text=f"the reamender of{n1} and {n2} is{e}")
def d():
    n1 = int(e1.get())
    n2=int(e2.get())
    q=n1/n2
    print(q)
    l3.config(text=f"{n1} divided by {n2} is {q}")
l1=Label(win,text="welcome to app",font=("arial",16,"bold"),bg="black",fg="white")
l1.pack()
l2=Label(win,text="welcome my name is swarnim",font=("arial",23,"bold"),bg="white",fg="blue")
l2.pack()
l3=Label(win,text="answrer will apper here",font =("ariel",16,"bold"),fg= "red"   )
l3.pack()
b1=Button(win,text="we find sums yeah!",command=give)
b1.pack()
b2=Button(win,text="we find difference whoo!",command=su)
b2.pack()
b3=Button(win,text="we are the best mh hm we find  multi ply cation who yeah yeha",command=m)
b3.pack()
b4=Button(win,text="div i so n",command=d)
b4.pack()
b5=Button(win,text="we find you the reimandeer",command=mode)
b5.pack()
e1=Entry(win)
e1.pack()
e2=Entry(win)
e2.pack()
win.mainloop
