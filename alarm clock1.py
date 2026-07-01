import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import time
import threading
import winsound

def alarm():
    alarm_time = entry.get()

    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        if current_time == alarm_time:
            winsound.Beep(1000, 2000)
            messagebox.showinfo("Alarm", "Time's Up!")
            break

        time.sleep(1)

def start_alarm():
    threading.Thread(target=alarm).start()

root = tk.Tk()
root.title("Alarm Clock")
root.geometry("300x150")

label = tk.Label(root, text="Enter Alarm Time (HH:MM:SS)")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Set Alarm", command=start_alarm)
button.pack(pady=10)

root.mainloop()