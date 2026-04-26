import pytest
import allure
import requests
from courier import register_new_courier_and_return_login_password, generate_random_string
from data import BASE_URL, Endpoints, ErrorMessages, CourierData, TestData

@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_id_for_deletion):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": password,
                "firstName": first_name
            }
        )
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(login, password)
        
        assert response.status_code == 201
        assert response.json()["ok"] == True

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, courier_id_for_deletion):
        courier_data = register_new_courier_and_return_login_password()
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(courier_data[0], courier_data[1])
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": courier_data[0],
                "password": courier_data[1],
                "firstName": courier_data[2]
            }
        )
        
        assert response.status_code == 409
        assert response.json()["message"] == ErrorMessages.LOGIN_ALREADY_USED

    @allure.title("Чтобы создать курьера, нужно передать в ручку все обязательные поля")
    def test_create_courier_all_required_fields(self, courier_id_for_deletion):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": password,
                "firstName": first_name
            }
        )
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(login, password)
        
        assert response.status_code == 201
        assert response.json()["ok"] == True

    @allure.title("Запрос возвращает правильный код ответа")
    def test_create_courier_returns_correct_status_code(self, courier_id_for_deletion):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": password,
                "firstName": first_name
            }
        )
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(login, password)
        
        assert response.status_code == 201

    @allure.title("Успешный запрос возвращает ok: true")
    def test_create_courier_returns_ok_true(self, courier_id_for_deletion):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": password,
                "firstName": first_name
            }
        )
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(login, password)
        
        assert response.json()["ok"] == True

    @allure.title("Если отсутствует поле login, запрос возвращает ошибку")
    def test_create_courier_missing_login_returns_error(self):
        payload = CourierData.get_missing_login()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data=payload
        )
        
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.INSUFFICIENT_DATA_FOR_CREATION

    @allure.title("Если отсутствует поле password, запрос возвращает ошибку")
    def test_create_courier_missing_password_returns_error(self):
        payload = CourierData.get_missing_password()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data=payload
        )
        
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.INSUFFICIENT_DATA_FOR_CREATION


    @allure.title("Если создать пользователя с логином, который уже есть, возвращается ошибка")
    def test_create_courier_duplicate_login(self, courier_id_for_deletion):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": password,
                "firstName": first_name
            }
        )
        
        courier_id_for_deletion["id"] = TestData.get_courier_id(login, password)
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER}",
            data={
                "login": login,
                "password": "different_password",
                "firstName": "different_name"
            }
        )
        
        assert response.status_code == 409
        assert response.json()["message"] == ErrorMessages.LOGIN_ALREADY_USED