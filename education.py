import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class EducationFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        tk.Label(self, text="Education", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=5)

        tk.Label(frm, text="Course").grid(row=0, column=0, pady=4, sticky="w")
        self.course_entry = tk.Entry(frm, width=30)
        self.course_entry.grid(row=0, column=1, pady=4)

        tk.Label(frm, text="Institute").grid(row=1, column=0, pady=4, sticky="w")
        self.institute_entry = tk.Entry(frm, width=30)
        self.institute_entry.grid(row=1, column=1, pady=4)

        tk.Label(frm, text="Year").grid(row=2, column=0, pady=4, sticky="w")
        self.year_entry = tk.Entry(frm, width=30)
        self.year_entry.grid(row=2, column=1, pady=4)

        tk.Label(frm, text="Percentage").grid(row=3, column=0, pady=4, sticky="w")
        self.percent_entry = tk.Entry(frm, width=30)
        self.percent_entry.grid(row=3, column=1, pady=4)

        tk.Button(self, text="Add Education", width=20, command=self.add_record).pack(pady=10)

        self.listbox = tk.Listbox(self, width=70)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Delete Selected", command=self.delete_record).pack(pady=5)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

        self.record_ids = []

    def on_show(self):
        self.load_records()

    def add_record(self):
        course = self.course_entry.get()
        institute = self.institute_entry.get()
        year = self.year_entry.get()
        percent = self.percent_entry.get()

        if course == "":
            messagebox.showerror("Error", "Course name required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("INSERT INTO education (user_id, course, institute, year, percentage) VALUES (%s,%s,%s,%s,%s)",
                        (session.current_user_id, course, institute, year, percent))
            con.commit()
            cur.close()
            con.close()

            self.course_entry.delete(0, tk.END)
            self.institute_entry.delete(0, tk.END)
            self.year_entry.delete(0, tk.END)
            self.percent_entry.delete(0, tk.END)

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
            cur.execute("SELECT id, course, institute, year, percentage FROM education WHERE user_id=%s",
                        (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                text = r[1] + " - " + str(r[2]) + " (" + str(r[3]) + ") " + str(r[4]) + "%"
                self.listbox.insert(tk.END, text)
                self.record_ids.append(r[0])
        except Exception as e:
            print(e)

    def delete_record(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        rec_id = self.record_ids[idx]
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("DELETE FROM education WHERE id=%s", (rec_id,))
            con.commit()
            cur.close()
            con.close()
            self.load_records()
        except Exception as e:
            print(e)
