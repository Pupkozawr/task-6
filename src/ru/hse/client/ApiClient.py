import socket
import requests
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url):
        self.connection_uri = url.rstrip("/")

    def _post(self, path, data):
        try:
            response = requests.post(
                f"{self.connection_uri}{path}", json=data, timeout=10
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", dict(login=login, session=session, amount=balance)
        )

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/deposit", dict(login=login, session=session, amount=balance)
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", dict(login=login, session=session))

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", dict(login=login, password=password))

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", dict(login=login, password=password))

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post("/account/logout", dict(login=login, session=active_session))

    def ping(self, host: str, retry_count: int) -> bool:
        for _ in range(retry_count):
            try:
                with socket.create_connection((host, 7000), timeout=1):
                    return True
            except OSError:
                continue
        return False
