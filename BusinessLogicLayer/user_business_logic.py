import hashlib
from Common.ResponseModel.response import Response
from DataAccessLayer.user_data import UserDataAccess

class UserBusinessLogic:
    def __init__(self):
        self.user_data_access=UserDataAccess()

    def register_user(self,firstname,lastname,username,password):
        if len(firstname)<3 or len(lastname)<3 or len(username)<3 or len(password)<4:
            return Response(False,"Please enter correct value.",None)
        password_hash=hashlib.md5(password.encode()).hexdigest()
        self.user_data_access.insert_user(firstname,lastname,username,password_hash)
        return Response(True,None,None)

    def login(self,username,password):
        if len(username)<3 or len(password)<4:
            return Response(False,"Invalid request",None)
        password_hash = hashlib.md5(password.encode()).hexdigest()
        user=self.user_data_access.check_user_pass(username,password_hash)
        if not user:
            return Response(False,"Invalid username or password",None)
        if user.status==0:
            return Response(False,"Your account is deactivate.",None)
        return Response(True,None,user)

    def check_user_for_accoun_data(self,current_user):
        if  not current_user.status:
            return Response(False,"Your account is deactivate",None)
        return Response(True,None,None)

    def get_user_list(self,current_user):
        if current_user.status==0:
            return Response(False,"Your account is deactivate",None)
        if current_user.show_role_title()!="Admin":
            return Response(False,"access denied",None)
        user_list=self.user_data_access.get_user_list(current_user.id)
        return Response(True,None,user_list)

    def active(self,current_user,user_list):
        if current_user.status == 0:
            return Response(False, "Your account is deactivate", None)
        if current_user.show_role_title() != "Admin":
            return Response(False, "access denied", None)
        for user in user_list:
            self.user_data_access.update_status(user,1)
        return Response(True,None, None)


    def deactivate(self,current_user,user_list):
        if current_user.status == 0:
            return Response(False, "Your account is deactivate", None)
        if current_user.show_role_title() != "Admin":
            return Response(False, "access denied", None)
        for user in user_list:
            self.user_data_access.update_status(user,0)
        return Response(True,None, None)

    def change_role(self,current_user,user_id,new_role):
        if current_user.status == 0:
            return Response(False, "Your account is deactivate", None)
        if current_user.show_role_title() != "Admin":
            return Response(False, "access denied", None)
        user=self.user_data_access.get_user_with_id(user_id)
        if user.status==0 and new_role=="1":
            return Response(False,"It is not possible to change the role to admin, it is disabled",None)
        self.user_data_access.update_role(user_id,new_role)
        return Response(True,None,None)


