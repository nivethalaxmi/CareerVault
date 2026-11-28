import tkinter as tk
from tkinter import messagebox
from database import get_connection


class RegisterFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        tk.Label(self, text="Register - X10THINK CareerVault", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=10)

        tk.Label(frm, text="Full Name").grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(frm, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        tk.Label(frm, text="Email").grid(row=1, column=0, sticky="w", pady=5)
        self.email_entry = tk.Entry(frm, width=30)
        self.email_entry.grid(row=1, column=1, pady=5)

        tk.Label(frm, text="Username").grid(row=2, column=0, sticky="w", pady=5)
        self.user_entry = tk.Entry(frm, width=30)
        self.user_entry.grid(row=2, column=1, pady=5)

        tk.Label(frm, text="Password").grid(row=3, column=0, sticky="w", pady=5)
        self.pass_entry = tk.Entry(frm, width=30, show="*")
        self.pass_entry.grid(row=3, column=1, pady=5)

        tk.Button(self, text="Register", width=20, command=self.register_user).pack(pady=15)
        tk.Button(self, text="Back to Login", command=lambda: controller.show_frame("LoginFrame")).pack()

    def register_user(self):
        name = self.name_entry.get()
        email = self.email_entry.get()
        uname = self.user_entry.get()
        pwd = self.pass_entry.get()

        if uname == "" or pwd == "":
            messagebox.showerror("Error", "Username and password required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT * FROM users WHERE username=%s", (uname,))
            existing = cur.fetchone()

            if existing:
                messagebox.showerror("Error", "Username already taken")
            else:
                cur.execute("INSERT INTO users (username, password, full_name, email) VALUES (%s,%s,%s,%s)",
                            (uname, pwd, name, email))
                con.commit()
                messagebox.showinfo("Success", "Account created, please login")
                self.name_entry.delete(0, tk.END)
                self.email_entry.delete(0, tk.END)
                self.user_entry.delete(0, tk.END)
                self.pass_entry.delete(0, tk.END)
                self.controller.show_frame("LoginFrame")

            cur.close()
            con.close()
        except Exception as e:
            print(e)
            messagebox.showerror("DB Error", str(e))
