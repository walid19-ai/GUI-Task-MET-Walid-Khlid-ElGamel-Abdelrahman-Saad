import tkinter as tk
from tkinter import messagebox

def login():
    # For simplicity, this just shows a success message without actual authentication
    success_window = tk.Toplevel(root)
    success_window.title("Login Success")
    success_window.geometry("300x100")
    
    success_label = tk.Label(success_window, text="Login Successful!", font=("Arial", 14))
    success_label.pack(pady=20)
    
    close_button = tk.Button(success_window, text="Close", command=success_window.destroy)
    close_button.pack()

# Create the main window
root = tk.Tk()
root.title("Login Application")
root.geometry("300x200")

# Username label and entry
username_label = tk.Label(root, text="Username:")
username_label.pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack(pady=5)

# Password label and entry
password_label = tk.Label(root, text="Password:")
password_label.pack(pady=5)
password_entry = tk.Entry(root, show="*")  # Hide password input
password_entry.pack(pady=5)

# Login button
login_button = tk.Button(root, text="Login", command=login)
login_button.pack(pady=20)

# Start the GUI event loop
root.mainloop()