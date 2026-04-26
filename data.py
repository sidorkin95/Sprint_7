from datetime import datetime, timedelta
import random
import string
import requests

BASE_URL = 'https://qa-scooter.praktikum-services.ru'

class Endpoints:
    COURIER = '/api/v1/courier'
    COURIER_LOGIN = '/api/v1/courier/login'
    ORDERS = '/api/v1/orders'
    
    @staticmethod
    def courier_by_id(courier_id):
        return f"{Endpoints.COURIER}/{courier_id}"

class ErrorMessages:
    LOGIN_ALREADY_USED = "Этот логин уже используется"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    INSUFFICIENT_DATA_FOR_CREATION = "Недостаточно данных для создания учетной записи"
    INSUFFICIENT_DATA_FOR_LOGIN = "Недостаточно данных для входа"

class TestData:
    
    @staticmethod
    def get_courier_id(login, password):
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json={"login": login, "password": password}
        )
        return response.json()["id"]

class CourierData:
    @staticmethod
    def get_missing_login():
        return {"login": "", "password": "test_password", "firstName": "test_name"}
    
    @staticmethod
    def get_missing_password():
        return {"login": "test_login", "password": "", "firstName": "test_name"}
    
    @staticmethod
    def get_missing_first_name():
        return {"login": "test_login", "password": "test_password", "firstName": ""}
    
    @staticmethod
    def get_empty_login():
        return {"login": "", "password": "test_password"}
    
    @staticmethod
    def get_empty_password():
        return {"login": "test_login", "password": ""}

class LoginData:
    @staticmethod
    def get_wrong_credentials_params():
        return [
            ("логин", lambda login, password: {"login": "wrong_login", "password": password}),
            ("пароль", lambda login, password: {"login": login, "password": "wrong_password"})
        ]
    
    @staticmethod
    def get_nonexistent_user_payload():
        return {"login": "nonexistent_user", "password": "nonexistent_password"}

class OrderData:
    BASE_ORDER = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-06-06",
        "comment": "Saske, come back to Konoha"
    }
    
    @staticmethod
    def get_order_with_colors(colors):
        order = OrderData.BASE_ORDER.copy()
        if colors is not None:
            order["color"] = colors
        return order