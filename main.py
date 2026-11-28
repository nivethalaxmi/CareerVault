import tkinter as tk
import database

from login import LoginFrame
from register import RegisterFrame
from dashboard import DashboardFrame
from profile import ProfileFrame
from resume import ResumeFrame
from education import EducationFrame
from skills import SkillsFrame
from certificate import CertificateFrame
from project import ProjectFrame
from application import ApplicationFrame
from interview import InterviewFrame
from report import ReportFrame
from search import SearchFrame


class CareerVaultApp(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("X10THINK CareerVault")
        self.geometry("650x600")

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}

        frame_classes = [
            LoginFrame, RegisterFrame, DashboardFrame, ProfileFrame, ResumeFrame,
            EducationFrame, SkillsFrame, CertificateFrame, ProjectFrame,
            ApplicationFrame, InterviewFrame, ReportFrame, SearchFrame
        ]

        for F in frame_classes:
            name = F.__name__
            frame = F(container, self)
            self.frames[name] = frame
            frame.place(relwidth=1, relheight=1)  # stacking frames, same as tkraise style

        self.show_frame("LoginFrame")

    def show_frame(self, name):
        frame = self.frames[name]
        # if the frame has an on_show method, call it to refresh its data
        if hasattr(frame, "on_show"):
            frame.on_show()
        frame.tkraise()


if __name__ == "__main__":
    try:
        database.setup_database()
    except Exception as e:
        print("could not setup database, check your mysql server / password")
        print(e)

    app = CareerVaultApp()
    app.mainloop()
