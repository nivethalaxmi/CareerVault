import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class ProfileFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.profile_id = None

        tk.Label(self, text="Student Profile", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=10)

        tk.Label(frm, text="Phone").grid(row=0, column=0, sticky="w", pady=5)
        self.phone_entry = tk.Entry(frm, width=35)
        self.phone_entry.grid(row=0, column=1, pady=5)

        tk.Label(frm, text="Address").grid(row=1, column=0, sticky="w", pady=5)
        self.addr_entry = tk.Entry(frm, width=35)
        self.addr_entry.grid(row=1, column=1, pady=5)

        tk.Label(frm, text="DOB").grid(row=2, column=0, sticky="w", pady=5)
        self.dob_entry = tk.Entry(frm, width=35)
        self.dob_entry.grid(row=2, column=1, pady=5)

        tk.Label(frm, text="Objective").grid(row=3, column=0, sticky="w", pady=5)
        self.obj_entry = tk.Text(frm, width=27, height=4)
        self.obj_entry.grid(row=3, column=1, pady=5)

        tk.Button(self, text="Save Profile", width=20, command=self.save_profile).pack(pady=10)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack()

    def on_show(self):
        # called every time this frame gets loaded, fills existing data
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT id, phone, address, dob, objective FROM profile WHERE user_id=%s",
                        (session.current_user_id,))
            row = cur.fetchone()
            cur.close()
            con.close()

            self.phone_entry.delete(0, tk.END)
            self.addr_entry.delete(0, tk.END)
            self.dob_entry.delete(0, tk.END)
            self.obj_entry.delete("1.0", tk.END)

            if row:
                self.profile_id = row[0]
                self.phone_entry.insert(0, row[1] or "")
                self.addr_entry.insert(0, row[2] or "")
                self.dob_entry.insert(0, row[3] or "")
                self.obj_entry.insert("1.0", row[4] or "")
            else:
                self.profile_id = None
        except Exception as e:
            print(e)

    def save_profile(self):
        phone = self.phone_entry.get()
        addr = self.addr_entry.get()
        dob = self.dob_entry.get()
        objective = self.obj_entry.get("1.0", tk.END).strip()

        try:
            con = get_connection()
            cur = con.cursor()

            if self.profile_id:
                cur.execute("UPDATE profile SET phone=%s, address=%s, dob=%s, objective=%s WHERE id=%s",
                            (phone, addr, dob, objective, self.profile_id))
            else:
                cur.execute("INSERT INTO profile (user_id, phone, address, dob, objective) VALUES (%s,%s,%s,%s,%s)",
                            (session.current_user_id, phone, addr, dob, objective))

            con.commit()
            cur.close()
            con.close()
            messagebox.showinfo("Saved", "Profile saved successfully")
        except Exception as e:
            print(e)
            messagebox.showerror("DB Error", str(e))
