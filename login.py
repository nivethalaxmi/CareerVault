import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class LoginFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        tk.Label(self, text="X10THINK CareerVault", font=("Arial", 20, "bold")).pack(pady=30)
        tk.Label(self, text="Login", font=("Arial", 14)).pack(pady=5)

        frm = tk.Frame(self)
        frm.pack(pady=10)

        tk.Label(frm, text="Username").grid(row=0, column=0, sticky="w", pady=8)
        self.user_entry = tk.Entry(frm, width=30)
        self.user_entry.grid(row=0, column=1, pady=8)

        tk.Label(frm, text="Password").grid(row=1, column=0, sticky="w", pady=8)
        self.pass_entry = tk.Entry(frm, width=30, show="*")
        self.pass_entry.grid(row=1, column=1, pady=8)

        tk.Button(self, text="Login", width=20, command=self.login_user).pack(pady=15)
        tk.Button(self, text="Create new account", command=lambda: controller.show_frame("RegisterFrame")).pack()

    def login_user(self):
        uname = self.user_entry.get()
        pwd = self.pass_entry.get()

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT id, username, full_name FROM users WHERE username=%s AND password=%s", (uname, pwd))
            result = cur.fetchone()
            cur.close()
            con.close()

            if result:
                session.login_user(result[0], result[1])
                self.pass_entry.delete(0, tk.END)
                self.controller.show_frame("DashboardFrame")
                # refresh counts when dashboard opens
                self.controller.frames["DashboardFrame"].load_counts()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")
        except Exception as e:
            print(e)
            messagebox.showerror("DB Error", str(e))
