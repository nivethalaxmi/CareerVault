import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
from database import get_connection
import session


class ResumeFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller
        self.selected_path = ""

        tk.Label(self, text="Resume", font=("Arial", 16, "bold")).pack(pady=15)

        tk.Button(self, text="Choose Resume File", command=self.choose_file).pack(pady=5)
        self.file_lbl = tk.Label(self, text="No file selected")
        self.file_lbl.pack(pady=5)

        tk.Button(self, text="Save Resume Record", width=22, command=self.save_resume).pack(pady=10)

        tk.Label(self, text="Uploaded resumes:").pack(pady=5)
        self.listbox = tk.Listbox(self, width=60)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

    def choose_file(self):
        path = filedialog.askopenfilename()
        if path:
            self.selected_path = path
            self.file_lbl.config(text=path.split("/")[-1])

    def save_resume(self):
        if self.selected_path == "":
            messagebox.showerror("Error", "Choose a file first")
            return
        try:
            con = get_connection()
            cur = con.cursor()
            fname = self.selected_path.split("/")[-1]
            today = datetime.now().strftime("%Y-%m-%d")
            cur.execute("INSERT INTO resume (user_id, file_name, file_path, uploaded_on) VALUES (%s,%s,%s,%s)",
                        (session.current_user_id, fname, self.selected_path, today))
            con.commit()
            cur.close()
            con.close()
            messagebox.showinfo("Saved", "Resume record saved")
            self.load_list()
        except Exception as e:
            print(e)
            messagebox.showerror("DB Error", str(e))

    def on_show(self):
        self.load_list()

    def load_list(self):
        self.listbox.delete(0, tk.END)
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT file_name, uploaded_on FROM resume WHERE user_id=%s", (session.current_user_id,))
            rows = cur.fetchall()
            cur.close()
            con.close()
            for r in rows:
                self.listbox.insert(tk.END, r[0] + "   (" + r[1] + ")")
        except Exception as e:
            print(e)
