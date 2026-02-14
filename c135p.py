from tkinter import *
window = Tk()
window.title("Product")
window.geometry("600x300")
window.configure(bg="#5B1919")

lbl=Label(text="LENTGH CONVERTOR APP", fg="#FFFFFF",bg="#4D2B2B")
lbl2=Label(text="Enter your lengh in inches.",bg="black",fg="#FFFFFF")
entry=Entry(bg="#BE6161",fg="#FFFFFF")
lbl3=Label(text="your lengh in centimetres is:",bg="black",fg="#FFFFFF")

def convrt():
    lengh=float(entry.get())
    up=lengh*2.54
    textarea.insert(END,up)

textarea=Text(bg="#D38080" ,fg="black")
button=Button(text="convert",bg="#A03131",fg="black",command=convrt)

lbl.pack()
lbl2.pack()
entry.pack()
lbl3.pack()
button.pack()
textarea.pack()
window.mainloop()
