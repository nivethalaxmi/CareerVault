import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import get_connection
import session


class ApplicationFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.record_ids = []

        tk.Label(self, text="Job Applications", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=5)

        tk.Label(frm, text="Company").grid(row=0, column=0, pady=4, sticky="w")
        self.company_entry = tk.Entry(frm, width=30)
        self.company_entry.grid(row=0, column=1, pady=4)

        tk.Label(frm, text="Role").grid(row=1, column=0, pady=4, sticky="w")
        self.role_entry = tk.Entry(frm, width=30)
        self.role_entry.grid(row=1, column=1, pady=4)

        tk.Label(frm, text="Status").grid(row=2, column=0, pady=4, sticky="w")
        self.status_entry = tk.Entry(frm, width=30)
        self.status_entry.grid(row=2, column=1, pady=4)
        self.status_entry.insert(0, "Applied")

        tk.Button(self, text="Add Application", width=20, command=self.add_record).pack(pady=10)

        self.listbox = tk.Listbox(self, width=70)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Delete Selected", command=self.delete_record).pack(pady=5)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

    def on_show(self):
        self.load_records()

    def add_record(self):
        company = self.company_entry.get()
        role = self.role_entry.get()
        status = self.status_entry.get()
        today = datetime.now().strftime("%Y-%m-%d")

        if company == "":
            messagebox.showerror("Error", "Company name required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("INSERT INTO applications (user_id, company, role, status, applied_on) VALUES (%s,%s,%s,%s,%s)",
                        (session.current_user_id, company, role, status, today))
            con.commit()
            cur.close()
            con.close()
            self.company_entry.delete(0, tk.END)
            self.role_entry.delete(0, tk.END)
            self.load_records()
        except Exception as e:
            print(e)
            messagebox.showerror("DB Error", str(e))

    def load_records(self):
        self.listbox.delete(0, tk.END)
        self.record_ids = []
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT id, company, role, status, applied_on FROM applications WHERE user_id=%s",
                        (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                text = r[1] + " - " + str(r[2]) + " [" + str(r[3]) + "] on " + str(r[4])
                self.listbox.insert(tk.END, text)
                self.record_ids.append(r[0])
        except Exception as e:
            print(e)

    def delete_record(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        rec_id = self.record_ids[sel[0]]
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("DELETE FROM applications WHERE id=%s", (rec_id,))
            con.commit()
            cur.close()
            con.close()
            self.load_records()
        except Exception as e:
            print(e)
