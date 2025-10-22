import tkinter as tk
from tkinter import messagebox
from tkcalendar import Calendar
from datetime import datetime
import threading
import time

# ---------------- Reminder Checking Thread ---------------- #
def check_reminders():
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        for reminder in reminders:
            if reminder["datetime"] == now:
                messagebox.showinfo("Reminder", f"⏰ Reminder: {reminder['text']}")
                reminders.remove(reminder)
        time.sleep(30)  # Check every 30 seconds


# ---------------- Add Reminder Function ---------------- #
def add_reminder():
    date = cal.get_date()
    time_input = time_entry.get()
    reminder_text = reminder_entry.get()

    if not time_input or not reminder_text:
        messagebox.showwarning("Input Error", "Please enter time and reminder text!")
        return

    try:
        datetime_str = f"{date} {time_input}"
        datetime_obj = datetime.strptime(datetime_str, "%m/%d/%y %H:%M")
        reminders.append({"datetime": datetime_obj.strftime("%Y-%m-%d %H:%M"), "text": reminder_text})
        messagebox.showinfo("Success", "Reminder added successfully!")
        reminder_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)
        update_listbox()
    except ValueError:
        messagebox.showerror("Format Error", "Time format should be HH:MM (24-hour).")


# ---------------- Update Reminder List ---------------- #
def update_listbox():
    reminder_listbox.delete(0, tk.END)
    for reminder in reminders:
        reminder_listbox.insert(tk.END, f"{reminder['datetime']} → {reminder['text']}")


# ---------------- Main App ---------------- #
root = tk.Tk()
root.title("🗓️ Calendar & Reminder App")
root.geometry("400x500")
root.config(bg="#f4f6f7")

reminders = []

tk.Label(root, text="📅 Select Date:", bg="#f4f6f7", font=("Arial", 12, "bold")).pack(pady=5)
cal = Calendar(root, selectmode="day", date_pattern="mm/dd/yy")
cal.pack(pady=10)

tk.Label(root, text="⏰ Enter Time (24-hour format HH:MM):", bg="#f4f6f7", font=("Arial", 11)).pack()
time_entry = tk.Entry(root, width=15, justify='center')
time_entry.pack(pady=5)

tk.Label(root, text="📝 Reminder Text:", bg="#f4f6f7", font=("Arial", 11)).pack()
reminder_entry = tk.Entry(root, width=30)
reminder_entry.pack(pady=5)

tk.Button(root, text="Add Reminder", bg="#5DADE2", fg="white", command=add_reminder, width=20).pack(pady=10)

tk.Label(root, text="📋 Upcoming Reminders:", bg="#f4f6f7", font=("Arial", 11, "bold")).pack(pady=5)
reminder_listbox = tk.Listbox(root, width=50, height=10)
reminder_listbox.pack(pady=5)

# Start thread for checking reminders
thread = threading.Thread(target=check_reminders, daemon=True)
thread.start()

root.mainloop()
