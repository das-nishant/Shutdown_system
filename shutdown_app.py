import os
import tkinter as tk
from tkinter import messagebox


print("Script started ✅")
# Shutdown function
def shutdown():
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to shutdown?")
    if confirm:
        os.system("shutdown /s /t 1")

# Restart function
def restart():
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to restart?")
    if confirm:
        os.system("shutdown /r /t 1")

# Logout function
def logout():
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to logout?")
    if confirm:
        os.system("shutdown /l")

# Cancel (just closes the app)
def cancel():
    root.destroy()

# Tkinter window setup
root = tk.Tk()
root.title("Shutdown App")
root.geometry("300x200")

label = tk.Label(root, text="Choose an Action", font=("Arial", 14))
label.pack(pady=15)

btn_shutdown = tk.Button(root, text="Shutdown", command=shutdown, bg="red", fg="white", width=15)
btn_shutdown.pack(pady=5)

btn_restart = tk.Button(root, text="Restart", command=restart, bg="orange", fg="black", width=15)
btn_restart.pack(pady=5)

btn_logout = tk.Button(root, text="Logout", command=logout, bg="blue", fg="white", width=15)
btn_logout.pack(pady=5)

btn_cancel = tk.Button(root, text="Cancel", command=cancel, bg="green", fg="white", width=15)
btn_cancel.pack(pady=5)

root.mainloop()
