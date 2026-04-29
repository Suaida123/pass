import tkinter as tk
import re
from PIL import Image,ImageTk



def validate_password():
    password=entry.get()

    if len(password)<8:
        r_label.config(text="Password must be at least 8 characters long.",fg="red")
    
    elif not re.search(r"[A-Z]",password):
        r_label.config(text="Password must contain at least one uppercase letter.",fg="red")

    elif not re.search(r"[a-z]",password):
         r_label.config(text="Password must contain at least one lowercase letter.",fg="red")

    elif not re.search(r"[0-9]",password):
         r_label.config(text="Password must contain at least one digit.",fg="red")
    
    elif not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        r_label.config(text="Password must contain at least one special character.",fg="red")

    else:
        r_label.config(text="Password is valid✅",fg="green")
    



root=tk.Tk()
root.title("🔐Password Validator")
root.geometry("450x350")

img=Image.open("pass.jpg")
img=img.resize((450,350))
photo = ImageTk.PhotoImage(img)
p_label=tk.Label(root,image=photo)
p_label.place(x=0,y=0)

label=tk.Label(root,text="Enter Password:",bg="#031027",fg="white",font=("Arial",11))
label.place(x=30,y=50)

entry=tk.Entry(root,show="*",font=("Arial",11),width=25)
entry.place(x=150,y=50)



def toggle_password():
    if entry.cget('show') == '*':
        entry.config(show='')
    else:
        entry.config(show='*')

toggle_btn = tk.Button(root, text="👁", command=toggle_password)
toggle_btn.place(x=360, y=50)


btn=tk.Button(root,text="Validate",bg="#031027",fg="white",command=validate_password)
btn.place(x=170,y=100)

r_label=tk.Label(root,text="",bg="#011434",font=("Arial",10))
r_label.place(x=30,y=70)

root.mainloop()