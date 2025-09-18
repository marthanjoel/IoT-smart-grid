import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os

class SmartGridGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("IoT Smart Grid Simulator")
        self.geometry("400x200")
        self.create_widgets()

    def create_widgets(self):
        ttk.Label(self, text="IoT Smart Grid Simulator", font=("Arial", 16)).pack(pady=10)

        self.run_button = ttk.Button(self, text="Run Simulation", command=self.run_simulation)
        self.run_button.pack(pady=10)

        self.status_label = ttk.Label(self, text="Status: Idle")
        self.status_label.pack(pady=10)

        self.exit_button = ttk.Button(self, text="Exit", command=self.destroy)
        self.exit_button.pack(pady=10)

    def run_simulation(self):
        self.status_label.config(text="Status: Running simulation...")
        self.update()

        try:
            # Run the main simulation script
            subprocess.run(["python3", "main.py"], check=True)
            self.status_label.config(text="Status: Simulation completed")
            messagebox.showinfo("Simulation Finished", "Simulation completed successfully!\nCheck generated plots.")
        except subprocess.CalledProcessError:
            self.status_label.config(text="Status: Simulation failed")
            messagebox.showerror("Error", "Simulation failed. Check console for errors.")

if __name__ == "__main__":
    app = SmartGridGUI()
    app.mainloop()
