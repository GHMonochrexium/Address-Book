import tkinter as tk
from tkinter import messagebox
screen = tk.Tk()
screen.title("My Adress Book")
screen.configure(bg="lightgrey")
screen.geometry("1000x1000")
def AddDetails():
    file=open("textfile.txt","a")
    name= e1.get()
    address= e2.get()
    email= e3.get()
    contact= e4.get()
    result="Your name is:"+ name + "Your address is"+ address+ "Your email is:"+ email + "Your contact is"+ contact
    file.write(result)
    messagebox.showinfo("Success", "Successfully added Details")
    file.write("\n")
    file.close()
label1 = tk.Label(text="Adress Book",font=("Arial", 25), width= 35, height=2, bg="lightgrey",fg="black")
label1.place(x=150,y=50)
label2 = tk.Label(text="Enter your name:",font=("Arial", 16), width= 15, height=1, bg="lightgrey",fg="black", )
label2.place(x=500,y=200)
label3 = tk.Label(text="Enter your address:",font=("Arial", 16), width= 15, height=1, bg="lightgrey",fg="black", )
label3.place(x=500,y=300)
label4 = tk.Label(text="Enter your email:",font=("Arial", 16), width= 15, height=1, bg="lightgrey",fg="black", )
label4.place(x=500,y=400)
label5 = tk.Label(text="Enter contact number:",font=("Arial", 16), width= 19, height=1, bg="lightgrey",fg="black", )
label5.place(x=500,y=500)
b1 = tk.Button(text="Open",font=("Arial", 16), width= 10, height=1, bg="lightblue",fg="black")
b1.place(x=300,y=150)
b2 = tk.Button(text="Add Details",font=("Arial", 16), width= 10, height=1, bg="lightblue",fg="black", command=AddDetails)
b2.place(x=300,y=650)
e1 = tk.Entry(width=25)
e1.place(x=700, y=200)
e2 = tk.Entry(width=25)
e2.place(x=700, y=300)
e3 = tk.Entry(width=25)
e3.place(x=700, y=400)
e4 = tk.Entry(width=25)
e4.place(x=800, y=500)
t1 = tk.Text(width=50,height=20)
t1.place(x=50, y=250)








screen.mainloop()