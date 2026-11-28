import tkinter as tk
from database import get_connection
import session


class DashboardFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        self.title_lbl = tk.Label(self, text="Dashboard", font=("Arial", 18, "bold"))
        self.title_lbl.pack(pady=15)

        self.counts_frame = tk.Frame(self)
        self.counts_frame.pack(pady=10)

        self.count_labels = {}
        items = ["education", "skills", "certificates", "projects", "applications", "interviews"]
        for i, item in enumerate(items):
            lbl = tk.Label(self.counts_frame, text=item.capitalize() + ": 0", font=("Arial", 11))
            lbl.grid(row=i // 2, column=i % 2, padx=20, pady=8, sticky="w")
            self.count_labels[item] = lbl

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=20)

        pages = [
            ("Profile", "ProfileFrame"),
            ("Resume", "ResumeFrame"),
            ("Education", "EducationFrame"),
            ("Skills", "SkillsFrame"),
            ("Certificates", "CertificateFrame"),
            ("Projects", "ProjectFrame"),
            ("Applications", "ApplicationFrame"),
            ("Interviews", "InterviewFrame"),
            ("Report", "ReportFrame"),
            ("Search", "SearchFrame"),
        ]

        for i, (label, frame_name) in enumerate(pages):
            b = tk.Button(btn_frame, text=label, width=18,
                          command=lambda f=frame_name: controller.show_frame(f))
            b.grid(row=i // 2, column=i % 2, padx=10, pady=5)

        tk.Button(self, text="Logout", width=15, command=self.logout).pack(pady=15)

    def logout(self):
        session.logout_user()
        self.controller.show_frame("LoginFrame")

    def load_counts(self):
        # pull counts from mysql for current user
        if session.current_user_id is None:
            return
        try:
            con = get_connection()
            cur = con.cursor()
            tables = ["education", "skills", "certificates", "projects", "applications", "interviews"]
            for t in tables:
                cur.execute(f"SELECT COUNT(*) FROM {t} WHERE user_id=%s", (session.current_user_id,))
                c = cur.fetchone()[0]
                self.count_labels[t].config(text=t.capitalize() + ": " + str(c))
            cur.close()
            con.close()
        except Exception as e:
            print("count error", e)
