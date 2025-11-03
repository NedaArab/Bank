from PresentationLayer.Frames.home import HomeFrame
from PresentationLayer.Frames.turnover import TurnoverFrame
from PresentationLayer.Frames.update_account import UpdateAccountFrame
from PresentationLayer.window import MainWindow
from PresentationLayer.Frames.user_login import UserLoginFrame
from PresentationLayer.Frames.new_account import NewAccountFrame
from PresentationLayer.Frames.user_management import UserManagementFrame
from PresentationLayer.Frames.register import UserRegisterFrame
class MainView:
    def __init__(self):
        self.window=MainWindow()
        self.frames={}

        self.add_frame("register",UserRegisterFrame(self.window,self))
        self.add_frame("turnover",TurnoverFrame(self.window,self))
        self.add_frame("user_management",UserManagementFrame(self.window,self))
        self.add_frame("update_account",UpdateAccountFrame(self.window,self))
        self.add_frame("new_account",NewAccountFrame(self.window,self))
        self.add_frame("home",HomeFrame(self.window,self))
        self.add_frame("login",UserLoginFrame(self.window,self))

        self.window.show()

    def add_frame(self,name,frame):
        self.frames[name]=frame
        frame.grid(row=0,column=0,sticky="nsew")

    def switch_frame(self,name):
        frame=self.frames[name]
        frame.tkraise()
        return frame
