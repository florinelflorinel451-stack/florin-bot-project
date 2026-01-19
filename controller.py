import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys

# Variabile globale pentru procese
flask_process = None
ngrok_process = None

# Funcția pentru pornire
def start_flask():
    global flask_process, ngrok_process

    if flask_process is None:
        # Folderul unde rulează controller.exe
        if getattr(sys, 'frozen', False):
            base_dir = os.path.dirname(sys.executable)
        else:
            base_dir = os.path.dirname(os.path.abspath(__file__))

        exe_path = os.path.join(base_dir, "chatbotFB.exe")
        messagebox.showinfo("Debug", f"Caută fișierul:\n{exe_path}")

        if os.path.exists(exe_path):
            # Pornește chatbotFB.exe
            flask_process = subprocess.Popen(exe_path, shell=False)
            status_label.config(text="Botul este ACTIV (.exe)")
        else:
            messagebox.showerror("Eroare", f"Nu am găsit:\n{exe_path}")
    else:
        status_label.config(text="Botul rulează deja")

    if ngrok_process is None:
        ngrok_path = os.path.join(base_dir, "ngrok.exe")
        if os.path.exists(ngrok_path):
            ngrok_process = subprocess.Popen([ngrok_path, "http", "5000"], shell=False, creationflags=subprocess.CREATE_NO_WINDOW)
        else:
            messagebox.showerror("Eroare", f"Nu am găsit:\n{ngrok_path}")

# Funcția pentru oprire
def stop_flask():
    global flask_process, ngrok_process

    if flask_process:
        # Oprește complet chatbotFB.exe și toate procesele copil
        subprocess.run(
            ["taskkill", "/F", "/T", "/IM", "chatbotFB.exe"],
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        flask_process = None

    if ngrok_process:
        # Oprește complet ngrok.exe și toate procesele copil
        subprocess.run(
            ["taskkill", "/F", "/T", "/IM", "ngrok.exe"],
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        ngrok_process = None

    status_label.config(text="Botul este OPRIT")

# Închidere elegantă la apăsarea X
def on_close():
    stop_flask()
    root.destroy()

# Interfața Tkinter
root = tk.Tk()
root.title("Control Bot FB")
root.geometry("250x150")

status_label = tk.Label(root, text="Botul este OPRIT", font=("Arial", 12))
status_label.pack(pady=10)

on_button = tk.Button(root, text="ON", command=start_flask, width=10, height=2, bg="green", fg="white")
on_button.pack(pady=5)

off_button = tk.Button(root, text="OFF", command=stop_flask, width=10, height=2, bg="red", fg="white")
off_button.pack(pady=5)

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()