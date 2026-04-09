import tkinter as tk
from datetime import datetime
import tzlocal

local_tz = tzlocal.get_localzone_name()

def log_event(event_type, key, keycode):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-2]
    line = f"{event_type:<10} | {key:<10} | {keycode:<5} | {timestamp} {local_tz}\n"

    with open("tk_key_log.txt", "a", encoding="utf-8") as file:
        file.write(line)

    output.insert(tk.END, line)
    output.see(tk.END)

def on_key_press(event):
    log_event("Натиснат", event.keysym, event.keycode)

def on_key_release(event):
    log_event("Отпуснат", event.keysym, event.keycode)

root = tk.Tk()
root.title("Keylogger")
root.geometry("500x500")

label = tk.Label(root, text="Натисни някой клавиш.",
                 font=("Arial", 14))
label.pack(pady=10)

output = tk.Text(root, font=("Arial", 12))
output.pack(fill="both", expand=True)

root.bind("<KeyPress>", on_key_press)
root.bind("<KeyRelease>", on_key_release)

with open("tk_key_log.txt", "w", encoding="utf-8") as file:
    file.write(f"Часова зона: {local_tz}\n")
    file.write("Събитие   | Клавиш     | Код   | Време\n")
    file.write("-" * 60 + "\n")

root.mainloop()