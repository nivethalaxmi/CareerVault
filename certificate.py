import tkinter as tk
from tkinter import messagebox
from database import get_connection
import session


class CertificateFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.record_ids = []

        tk.Label(self, text="Certificates", font=("Arial", 16, "bold")).pack(pady=15)

        frm = tk.Frame(self)
        frm.pack(pady=5)

        tk.Label(frm, text="Certificate Name").grid(row=0, column=0, pady=4, sticky="w")
        self.cert_entry = tk.Entry(frm, width=30)
        self.cert_entry.grid(row=0, column=1, pady=4)

        tk.Label(frm, text="Issued By").grid(row=1, column=0, pady=4, sticky="w")
        self.issuer_entry = tk.Entry(frm, width=30)
        self.issuer_entry.grid(row=1, column=1, pady=4)

        tk.Label(frm, text="Year").grid(row=2, column=0, pady=4, sticky="w")
        self.year_entry = tk.Entry(frm, width=30)
        self.year_entry.grid(row=2, column=1, pady=4)

        tk.Button(self, text="Add Certificate", width=20, command=self.add_record).pack(pady=10)

        self.listbox = tk.Listbox(self, width=65)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Delete Selected", command=self.delete_record).pack(pady=5)
        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

    def on_show(self):
        self.load_records()

    def add_record(self):
        cert = self.cert_entry.get()
        issuer = self.issuer_entry.get()
        year = self.year_entry.get()

        if cert == "":
            messagebox.showerror("Error", "Certificate name required")
            return

        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("INSERT INTO certificates (user_id, cert_name, issued_by, year) VALUES (%s,%s,%s,%s)",
                        (session.current_user_id, cert, issuer, year))
            con.commit()
            cur.close()
            con.close()
            self.cert_entry.delete(0, tk.END)
            self.issuer_entry.delete(0, tk.END)
            self.year_entry.delete(0, tk.END)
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
            cur.execute("SELECT id, cert_name, issued_by, year FROM certificates WHERE user_id=%s",
                        (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                self.listbox.insert(tk.END, r[1] + " - " + str(r[2]) + " (" + str(r[3]) + ")")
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
            cur.execute("DELETE FROM certificates WHERE id=%s", (rec_id,))
            con.commit()
            cur.close()
            con.close()
            self.load_records()
        except Exception as e:
            print(e)
