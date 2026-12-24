from tkinter import *
window = Tk()
window.title("Login App ")
window.geometry("400x400")

frame = Frame(master = window, height =200, width = 360, bg = "#d0efff")

lb1 = Label(master = frame, text = "Username", bg = "#3895D3", fg = "#FFFFFF", width = 12)
lb2 = Label(master = frame, text = "Email Id", bg = "#3895D3", fg = "#FFFFFF", width = 12)
lb3 = Label(master = frame, text = "Enter Password", bg = "#3895D3", fg = "#FFFFFF", width = 12)

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show = "*")

def display():
    name = name_entry.get()
    greet = "Hello " + name
    message = "\n Congratulations for your new account creation"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(bg = "#BEBEBE", fg = "black")

btn = Button( text = "Account Created", command = display, bg = "red")

frame.place(x = 20, y = 20)
lb1.place(x = 20, y = 20)
name_entry.place(x = 150, y = 20)  
lb2.place(x = 20, y = 80)
email_entry.place(x = 150, y = 80)
lb3.place(x = 20, y = 140)
pass_entry.place(x = 150, y = 140)
btn.place(x = 130, y = 210)
textbox.place( y =250)

window.mainloop()