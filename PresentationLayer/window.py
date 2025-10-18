from tkinter import Tk
class Window(Tk):
    def __init__(self,title="Bank"):
        super().__init__()
        self.title(title)
        self.geometry("700x300")

        self.grid_rowconfigure(0,weight=1)
        self.grid_columnconfigure(0,weight=1)


    def show(self):
        self.mainloop()