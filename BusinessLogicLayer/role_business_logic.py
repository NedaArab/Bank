from DataAccessLayer.role_data import RoleDataAccess
from Common.ResponseModel.response import Response

class RoleBusinessLogic:
    def __init__(self):
        self.role_data_access=RoleDataAccess()

    def get_role_list(self):
        role_list=self.role_data_access.get_role()
        if not role_list:
            return Response(False,"Nothing Role",None)
        return Response(True,None,role_list)
