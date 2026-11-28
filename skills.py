import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class SkillsFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.record_ids = []

        tk.Label(self, text="Skills", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=5)

        tk.Label(frm, text="Skill Name").grid(row=0, column=0, pady=4, sticky="w")
        self.skill_entry = tk.Entry(frm, width=30)
        self.skill_entry.grid(row=0, column=1, pady=4)

        tk.Label(frm, text="Level").grid(row=1, column=0, pady=4, sticky="w")
        self.level_entry = tk.Entry(frm, width=30)
        self.level_entry.grid(row=1, column=1, pady=4)
        self.level_entry.insert(0, "Beginner")

        tk.Button(self, text="Add Skill", width=20, command=self.add_record).pack(pady=10)

        self.listbox = tk.Listbox(self, width=60)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Delete Selected", command=self.delete_record).pack(pady=5)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

    def on_show(self):
        self.load_records()

    def add_record(self):
        skill = self.skill_entry.get()
        level = self.level_entry.get()

        if skill == "":
            messagebox.showerror("Error", "Skill name required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("INSERT INTO skills (user_id, skill_name, level) VALUES (%s,%s,%s)",
                        (session.current_user_id, skill, level))
            con.commit()
            cur.close()
            con.close()
            self.skill_entry.delete(0, tk.END)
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
            cur.execute("SELECT id, skill_name, level FROM skills WHERE user_id=%s", (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                self.listbox.insert(tk.END, r[1] + " - " + r[2])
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
            cur.execute("DELETE FROM skills WHERE id=%s", (rec_id,))
            con.commit()
            cur.close()
            con.close()
            self.load_records()
        except Exception as e:
            print(e)
