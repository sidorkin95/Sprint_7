import random
import string

# Основная ссылка
BASE_URL = 'https://qa-scooter.praktikum-services.ru'

# Ручки API
class Endpoints:
    COURIER = '/api/v1/courier'
    COURIER_LOGIN = '/api/v1/courier/login'
    ORDERS = '/api/v1/orders'
    ORDERS_LIST = '/api/v1/orders'

# Тестовые данные для создания курьера
class CourierData:
    @staticmethod
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))
    
    @staticmethod
    def get_valid_courier_data():
        return {
            "login": CourierData.generate_random_string(10),
            "password": CourierData.generate_random_string(10),
            "firstName": CourierData.generate_random_string(10)
        }
    
    @staticmethod
    def get_duplicate_courier_data(login, password, first_name):
        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }
    
    @staticmethod
    def get_courier_without_password():
        return {
            "login": CourierData.generate_random_string(10),
            "firstName": CourierData.generate_random_string(10)
        }
    
    @staticmethod
    def get_courier_without_login():
        return {
            "password": CourierData.generate_random_string(10),
            "firstName": CourierData.generate_random_string(10)
        }

# Тестовые данные для логина
class LoginData:
    @staticmethod
    def get_valid_login_data(login, password):
        return {
            "login": login,
            "password": password
        }
    
    @staticmethod
    def get_empty_password_with_login(login):
        return {
            "login": login,
            "password": ""
        }
    
    @staticmethod
    def get_empty_login():
        return {
            "login": "",
            "password": "1234"
        }
    
    @staticmethod
    def get_empty_password():
        return {
            "login": "test_login",
            "password": ""
        }
    
    @staticmethod
    def get_wrong_password(login):
        return {
            "login": login,
            "password": "wrong_password"
        }
    
    @staticmethod
    def get_nonexistent_user():
        return {
            "login": "nonexistent_" + str(random.randint(10000, 99999)),
            "password": "random_password"
        }

# Тестовые данные для создания заказа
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
    
    @staticmethod
    def get_order_without_color():
        return OrderData.BASE_ORDER.copy()

# Сообщения об ошибках
class ErrorMessages:
    # Ошибки создания курьера
    INSUFFICIENT_DATA = "Недостаточно данных для создания учетной записи"
    LOGIN_ALREADY_USED = "Этот логин уже используется"
    
    # Ошибки логина
    INSUFFICIENT_DATA_FOR_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    
    # Ошибки получения заказов
    COURIER_NOT_FOUND = "Курьер с идентификатором {courier_id} не найден"

# Заголовки
class Headers:
    JSON = {'Content-Type': 'application/json'}