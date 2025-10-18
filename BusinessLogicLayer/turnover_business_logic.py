from DataAccessLayer.turnover_data import TurnoverDataAccess
from BusinessLogicLayer.account_business_logic import AccountBusinessLogic
from DataAccessLayer.account_data import AccountDataAccess
from Common.ResponseModel.response import Response

class TurnoverBusinessLogic:
    def __init__(self):
        self.data_turnover_layer=TurnoverDataAccess()
        self.account_business_logic=AccountBusinessLogic()
        self.account_data_access=AccountDataAccess()

    def deposit(self, current_user, account_id, amount):
        try:
            float_amount = float(amount)
            if float_amount<0:
                return Response(False, "Please enter the correct amount.", None)
            result = self.account_business_logic.get_account_with_id(current_user, account_id)
            if not result.success:
                return Response(False, "access denied", None)
            if result.data.status == 0:
                return Response(False, "this account is deactivate", None)
            elif result.data.status == 1:
                self.data_turnover_layer.insert_turnover(account_id, amount, 0)
                new_balance = result.data.balance + float_amount
                self.account_data_access.update_balance_account(account_id,new_balance)
                return Response(True,None,None)
        except ValueError:
            return Response(False, "please enter the correct amount.", None)

    def withdraw(self,current_user,account_id,amount):
        try:
            float_amount = float(amount)
            if float_amount<0:
                return Response(False, "Please enter the correct amount.", None)
            result = self.account_business_logic.get_account_with_id(current_user, account_id)
            if not result.success:
                return Response(False, "Access denied", None)
            if result.data.status == 0:
                return Response(False, "Account is deactivate", None)
            elif result.data.status == 1:
                if result.data.balance < float_amount:
                    return Response(False,"Insufficient balance",None)
                self.data_turnover_layer.insert_turnover(account_id, 0, amount)
                new_balance=result.data.balance-float_amount
                self.account_data_access.update_balance_account(account_id, new_balance)
                return Response(True, None, new_balance)
        except ValueError:
            return Response(False, "Please enter the correct amount.", None)







