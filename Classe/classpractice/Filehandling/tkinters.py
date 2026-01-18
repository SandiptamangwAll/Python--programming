from tkinter import *
app=Tk()

app.title("title")
app.geometry("500x500")
app.minsize(500,600)
app.maxsize(500,600)
def printdata():
    data=ent.get()
    data2=ent2.get()
    sum = int (data) + int (data2)
    lab.config(text=sum)

ent=Entry(app)
ent.pack(pady=10)
ent2=Entry(app)
ent2.pack(pady=10)

butt=Button(app,text="clickme", command=printdata)
butt.pack(pady=10)
lab=Label(app,text="input data: ")
lab.pack()

app.mainloop()