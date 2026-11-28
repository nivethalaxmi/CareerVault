import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class ProjectFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.record_ids = []

        tk.Label(self, text="Projects", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=5)

        tk.Label(frm, text="Title").grid(row=0, column=0, pady=4, sticky="w")
        self.title_entry = tk.Entry(frm, width=30)
        self.title_entry.grid(row=0, column=1, pady=4)

        tk.Label(frm, text="Tech Used").grid(row=1, column=0, pady=4, sticky="w")
        self.tech_entry = tk.Entry(frm, width=30)
        self.tech_entry.grid(row=1, column=1, pady=4)

        tk.Label(frm, text="Description").grid(row=2, column=0, pady=4, sticky="nw")
        self.desc_entry = tk.Text(frm, width=23, height=4)
        self.desc_entry.grid(row=2, column=1, pady=4)

        tk.Button(self, text="Add Project", width=20, command=self.add_record).pack(pady=10)

        self.listbox = tk.Listbox(self, width=70)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Delete Selected", command=self.delete_record).pack(pady=5)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

    def on_show(self):
        self.load_records()

    def add_record(self):
        title = self.title_entry.get()
        tech = self.tech_entry.get()
        desc = self.desc_entry.get("1.0", tk.END).strip()

        if title == "":
            messagebox.showerror("Error", "Project title required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("INSERT INTO projects (user_id, title, description, tech_used) VALUES (%s,%s,%s,%s)",
                        (session.current_user_id, title, desc, tech))
            con.commit()
            cur.close()
            con.close()
            self.title_entry.delete(0, tk.END)
            self.tech_entry.delete(0, tk.END)
            self.desc_entry.delete("1.0", tk.END)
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
            cur.execute("SELECT id, title, tech_used FROM projects WHERE user_id=%s", (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                self.listbox.insert(tk.END, r[1] + " - " + str(r[2]))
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
            cur.execute("DELETE FROM projects WHERE id=%s", (rec_id,))
            con.commit()
            cur.close()
            con.close()
            self.load_records()
        except Exception as e:
            print(e)
