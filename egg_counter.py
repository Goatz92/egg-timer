import tkinter as tk
from tkinter import ttk

import sv_ttk

root = tk.Tk()
root.geometry('600x400')
root.title("Egg Timer")

root.timer_running = False

# Store radio button state
selected_option = tk.StringVar(value="3:00")

radio1 = ttk.Radiobutton(root, text="Soft-boiled", variable=selected_option, value="3:00")
radio2 = ttk.Radiobutton(root, text="Medium-soft", variable=selected_option, value="5:00")
radio3 = ttk.Radiobutton(root, text="Hard-boiled", variable=selected_option, value="10:00")

radio1.pack(pady=5)
radio2.pack(pady=5)
radio3.pack(pady=5)

def show_selected_option():
    timer_label.config(text=selected_option.get())

# Get user input for time
def handle_time():
    show_selected_option()
    time_str = selected_option.get().strip()
    parts = time_str.split(":")
    minutes = int(parts[0])
    seconds = int(parts[1])
    time_str = f"{minutes:02}:{seconds:02}"
    timer_label.config(text=time_str)
    return minutes, seconds

submit_button = ttk.Button(root, text='Submit', command=handle_time)
submit_button.pack()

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