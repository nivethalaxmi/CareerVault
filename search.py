import tkinter as tk
from database import get_connection
import session


class SearchFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.controller = controller

        tk.Label(self, text="Search", font=("Arial", 16, "bold")).pack(pady=15)

        top = tk.Frame(self)
        top.pack(pady=5)

        tk.Label(top, text="Search in:").grid(row=0, column=0, padx=5)
        self.category = tk.StringVar(self)
        self.category.set("projects")
        options = ["education", "skills", "certificates", "projects", "applications", "interviews"]
        tk.OptionMenu(top, self.category, *options).grid(row=0, column=1, padx=5)

        tk.Label(top, text="Keyword:").grid(row=0, column=2, padx=5)
        self.keyword_entry = tk.Entry(top, width=25)
        self.keyword_entry.grid(row=0, column=3, padx=5)

        tk.Button(self, text="Search", width=15, command=self.do_search).pack(pady=10)

        self.listbox = tk.Listbox(self, width=75)
        self.listbox.pack(pady=5)

        tk.Button(self, text="Back to Dashboard", command=lambda: controller.show_frame("DashboardFrame")).pack(pady=10)

        # main text column to search per table
        self.main_col = {
            "education": "course",
            "skills": "skill_name",
            "certificates": "cert_name",
            "projects": "title",
            "applications": "company",
            "interviews": "company",
        }

    def do_search(self):
        self.listbox.delete(0, tk.END)
        table = self.category.get()
        keyword = self.keyword_entry.get()
        col = self.main_col.get(table, "id")

        try:
            con = get_connection()
            cur = con.cursor()
            query = f"SELECT * FROM {table} WHERE user_id=%s AND {col} LIKE %s"
            cur.execute(query, (session.current_user_id, "%" + keyword + "%"))
            rows = cur.fetchall()
            cur.close()
            con.close()

            if not rows:
                self.listbox.insert(tk.END, "No records found")

            for r in rows:
                self.listbox.insert(tk.END, str(r))
        except Exception as e:
            print(e)
            self.listbox.insert(tk.END, "Search error: " + str(e))
