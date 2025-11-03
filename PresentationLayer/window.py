import ttkbootstrap
from ttkbootstrap import Window
class MainWindow(Window):
    def __init__(self,title="Bank"):
        super().__init__(themename="sandstone",iconphoto="PresentationLayer/Image/bank_icon.png")
        self.title(title)
        self.geometry("700x300")

        self.grid_rowconfigure(0,weight=1)
        self.grid_columnconfigure(0,weight=1)


    def show(self):
        self.mainloop()