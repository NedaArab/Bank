import sqlite3
from Common.ResponseModel.response import Response
from DataAccessLayer.account_data import AccountDataAccess
from BusinessLogicLayer.user_business_logic import UserBusinessLogic
class AccountBusinessLogic:
    def __init__(self):
        self.account_data_access=AccountDataAccess()
        self.user_business_logic=UserBusinessLogic()


    def get_account_list(self,current_user):
        result=self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False,"Your account id deactivate",None)

        account_list=self.account_data_access.get_account_list()
        return Response(True,None,account_list)

    def insert_account(self,current_user,firstname,lastname,national_code,opening_date,phone_number):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        if len(firstname)<3 or len(lastname)<3 or len(national_code)!=10 or  len(phone_number)!=11:
            return Response(False,"Please enter the correct number of characters.",None)
        if not(int(national_code) or int(phone_number)):
            return Response(False,"Please enter correct data",None)
        try:
            self.account_data_access.insert_account(firstname,lastname,national_code,opening_date,phone_number)
            return Response(True,None,None)
        except sqlite3.IntegrityError:
            return Response(False,"Duplicate National Code",None)

    def search(self,current_user,text):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        account_list=self.account_data_access.search_account(text)
        if len(account_list)==0:
            return Response(False,"Nothing found",None)
        return Response(True,None,account_list)

    def active(self,current_user,account_list):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        for account in account_list:
            self.account_data_access.update_account_status(account,1)
        return Response(True,None,None)

    def deactive(self,current_user,account_list):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        for account in account_list:
            self.account_data_access.update_account_status(account,0)
        return Response(True,None,None)

    def update(self,current_user,account_id,new_firstname,new_lastname, new_national_code, new_phone):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        if len(new_firstname) < 3 or len(new_lastname) < 3 or len(new_national_code) != 10 or len(new_phone) != 11:
            return Response(False, "Please enter the correct number of characters.", None)
        if not (int(new_national_code) or int(new_phone)):
            return Response(False, "Please enter correct data", None)
        try:
            self.account_data_access.update_account_info(account_id, new_firstname, new_lastname, new_national_code,
                                                         new_phone)
            return Response(True, None, None)
        except sqlite3.IntegrityError:
            return Response(False, "Duplicate National Code", None)

    def get_account_with_id(self,current_user,account_id):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        account=self.account_data_access.get_account_with_id(account_id)
        return Response(True,None,account)


    def delete(self,current_user,account_list):
        result = self.user_business_logic.check_user_for_accoun_data(current_user)
        if not result.success:
            return Response(False, "Your account id deactivate", None)
        self.account_data_access.delete_account(account_list)
        return Response(True,None,None)
