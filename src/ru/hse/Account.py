from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self.active_session: Optional[int] = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self):
        return self.active_session

    def _validate_response(self, response, numeric_codes):
        if response.code in (
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.INCORRECT_SESSION,
            OperationResponse.NOT_LOGGED,
        ):
            return OperationResponse(response.code)
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in numeric_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def _operate(self, method, amount=None):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        operation = getattr(self.storage, method)
        args = (self.login, self.active_session)
        response = operation(*args) if amount is None else operation(*args, amount)
        numeric_codes = (OperationResponse.SUCCEED,)
        if method == "withdraw":
            numeric_codes += (OperationResponse.NO_MONEY,)
        return self._validate_response(response, numeric_codes)

    def withdraw(self, amount):
        return self._operate("withdraw", amount)

    def deposit(self, amount):
        return self._operate("deposit", amount)

    def get_balance(self):
        return self._operate("get_balance")

    def init_data_storage(self, accounts_data):
        self.storage = accounts_data
