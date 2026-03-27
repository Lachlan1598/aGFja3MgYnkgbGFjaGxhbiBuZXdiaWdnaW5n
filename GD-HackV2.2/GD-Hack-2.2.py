# A Geometry Dash Hack Made By Lachlan Newbigging (@lachlan1111 - On Tiktok)

from tkinter.ttk import *
from tkinter import *
import time
import os
import sys
import requests

window = Tk()
def hack():
    print(f"Successfully Hacked Game @path: {pathEnt.get()}")


def start():
    print(f"Found Game, Path = {pathEnt.get()}")
    print("Starting Hack...")
    time.sleep(3)
    hack()

window.title("GD-Hack-2x2 - made by Lachlan Newbigging")
window.geometry("500x600")
window.resizable(False, False)
window.config(bg="#50098A")

title = Label(window, text="GD-Hack-2.2", bg="#50098A", font=("Arial", 40, "bold"), fg="#000000")
title.pack(pady=5)

pathEnt = Entry(window, width=40, font=("Arial", 25, "bold"), bg="#000000", fg="#FFFFFF")
pathEnt.pack(pady=20)

findBtn = Button(window, text="Find", font=("Arial", 25, "bold"), bg="#50098A", fg="#FFFFFF", width=10, command=start)
findBtn.pack(pady=5)

window.mainloop()