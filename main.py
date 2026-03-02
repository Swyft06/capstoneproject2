from tkinter import *
import random
import time

root = Tk()
root.title("Reaction Time Game")
root.geometry("400x300")

start_time = 0

def start_game():
    status_label.config(text="Wait for green...")
    root.after(random.randint(2000, 5000), turn_green)

def turn_green():
    global start_time
    root.config(bg="green")
    status_label.config(text="CLICK!")
    start_time = time.time()

def click():
    if root["bg"] == "green":
        reaction = time.time() - start_time
        status_label.config(text=f"Reaction time: {round(reaction, 3)} sec")
        root.config(bg="white")
    else:
        status_label.config(text="Too early!")

start_button = Button(root, text="Start", command=start_game)
start_button.pack(pady=20)

click_button = Button(root, text="Click!", command=click)
click_button.pack(pady=20)

status_label = Label(root, text="Press Start", font=("Arial", 14))
status_label.pack(pady=20)

root.mainloop()
