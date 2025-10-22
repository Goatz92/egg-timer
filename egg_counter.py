import tkinter as tk
from tkinter import ttk

import sv_ttk

root = tk.Tk()
root.geometry('600x400')
root.title("Timer with interface")

root.timer_running = False

def on_spinbox_change():
    spinbox.get()

max_minutes = 60
values_list = [f"{m:02}:{s:02}" for m in range(max_minutes + 1) for s in range(60)]
spinbox = tk.Spinbox(
    root,
    values = tuple(values_list),
    command=on_spinbox_change,
)

spinbox.config(cursor="hand2", bd=3, justify="center")
spinbox.pack(padx=20, pady=20)

# Get user input for time
def handle_time():
    time_str = spinbox.get()
    parts = time_str.split(":")
    minutes = int(parts[0])
    seconds = int(parts[1])
    time_str = f"{minutes:02}:{seconds:02}"
    timer_label.config(text=time_str)
    return minutes, seconds

time_button = ttk.Button(root, text='Submit', command=handle_time)
time_button.pack()

# Starts the timer count on click
def start_timer():
    if not root.timer_running:
        root.timer_running = True
        minutes, seconds = handle_time()
        print(minutes, seconds)
        update_timer(minutes, seconds)

def stop_timer():
    root.timer_running = False

# Update calls on itself until stop_timer/reset_timer are pressed
def update_timer(minutes, seconds):
    if root.timer_running:
        if minutes == 0 and seconds == 0:
            timer_label.config(text="Time Out!")
            print("Time Out!")
            stop_timer()
        else:
            if seconds == 0:
                minutes -= 1
                seconds = 60
            seconds -= 1
            time_str = f"{minutes:02}:{seconds:02}"
            timer_label.config(text=time_str)
            root.after(1000, update_timer, minutes, seconds)
        

# Stops the time and sets time_str to it's original state
def reset_timer():
    stop_timer()
    time_str = f"00:00"
    timer_label.config(text=time_str)

# Create the start & stop buttons
start_button = ttk.Button(root, text="Start time", command=start_timer)
stop_button = ttk.Button(root, text="Stop time", command=stop_timer)
reset_button = ttk.Button(root, text="Reset", command=reset_timer)
start_button.pack(pady=10)
stop_button.pack(pady=10)
reset_button.pack(pady=10)

# Create a label to display the time
timer_label = tk.Label(root, text="00:00", font="Helvetica")
timer_label.pack(pady=20)

# Add the theme
sv_ttk.set_theme("dark")

# Run the program
tk.mainloop()