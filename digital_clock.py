#!/usr/bin/env python3
import tkinter as tk
from time import strftime


def main():
    root = tk.Tk()
    root.title("Digital Clock")
    root.resizable(False, False)
    root.configure(bg="black")

    time_label = tk.Label(root, font=("Segoe UI", 72), bg="black", fg="cyan")
    time_label.pack(padx=20, pady=(20, 0))

    date_label = tk.Label(root, font=("Segoe UI", 20), bg="black", fg="white")
    date_label.pack(padx=10, pady=(0, 20))

    def update_clock():
        now = strftime("%I:%M:%S %p")
        today = strftime("%A, %B %d, %Y")
        time_label.config(text=now)
        date_label.config(text=today)
        root.after(200, update_clock)

    update_clock()
    root.mainloop()


if __name__ == '__main__':
    main()
