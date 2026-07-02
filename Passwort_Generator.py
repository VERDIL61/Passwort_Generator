import tkinter as tk
import tkinter.font as tkFont
import string
import random

root = tk.Tk()

# Icon laden
try:
    icon_img = tk.PhotoImage(file="password.png")
    root.iconphoto(False, icon_img)
except:
    print("Icon konnte nicht geladen werden: ", e)

root.title("Passwortgenerator")
root.geometry("500x200")
root.option_add("*Font", tkFont.Font(family="Arial", size=64)) # Fenster Name: schrift Formatierung

input_var = tk.IntVar(value=16)
tk.Label(root, text="Länge wählen: ").pack(padx=10, pady=6)
tk.Spinbox(root, from_=4, to=10000, textvariable=input_var).pack()

out = tk.Entry(root, width=40)
out.pack(padx=16, pady=10)

def gen():
    n = int(input_var.get())
    pwd = ""
    letter_options = string.ascii_letters + string.digits + string.punctuation

    for i in range(n):
        pwd += random.choice(letter_options)

    out.delete(0, "end")
    out.insert(0, pwd)

def copy_to_clip():
    root.clipboard_clear()
    root.clipboard_append(out.get())

tk.Button(root, text="Generieren", command=gen ).pack()
tk.Button(root, text="Copy", command=copy_to_clip).pack()

root.mainloop()
