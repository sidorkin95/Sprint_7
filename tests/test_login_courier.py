import pytest
import allure
import requests
from courier import register_new_courier_and_return_login_password
from data import BASE_URL, Endpoints, ErrorMessages, CourierData, LoginData

@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title("Курьер успешно авторизуется")
    def test_login_success(self, courier_id_for_deletion):
        courier_data = register_new_courier_and_return_login_password()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json={
                "login": courier_data[0],
                "password": courier_data[1]
            }
        )
        
        courier_id_for_deletion["id"] = response.json()["id"]
        
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Для авторизации нужно передать все обязательные поля")
    def test_login_all_required_fields(self, courier_id_for_deletion):
        courier_data = register_new_courier_and_return_login_password()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json={
                "login": courier_data[0],
                "password": courier_data[1]
            }
        )
        
        courier_id_for_deletion["id"] = response.json()["id"]
        
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Система вернёт ошибку, если неправильно указать {wrong_field}")
    @pytest.mark.parametrize("wrong_field, payload_func", LoginData.get_wrong_credentials_params())
    def test_login_wrong_credentials(self, courier_id_for_deletion, wrong_field, payload_func):
        courier_data = register_new_courier_and_return_login_password()
        
        login_response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json={
                "login": courier_data[0],
                "password": courier_data[1]
            }
        )
        courier_id_for_deletion["id"] = login_response.json()["id"]
        
        payload = payload_func(courier_data[0], courier_data[1])
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json=payload
        )
        
        assert response.status_code == 404
        assert response.json()["message"] == ErrorMessages.ACCOUNT_NOT_FOUND

    
    @allure.title("Если {field} не заполнен, запрос возвращает ошибку")
    @pytest.mark.parametrize("field, payload", [
        ("логин", CourierData.get_empty_login()),
        ("пароль", CourierData.get_empty_password())
    ])
    def test_empty_field_returns_error(self, field, payload):
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json=payload
        )
        
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.INSUFFICIENT_DATA_FOR_LOGIN

    @allure.title("Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    def test_login_nonexistent_user(self):
        payload = LoginData.get_nonexistent_user_payload()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json=payload
        )
        
        assert response.status_code == 404
        assert response.json()["message"] == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title("Успешный запрос возвращает id")
    def test_login_returns_id(self, courier_id_for_deletion):
        courier_data = register_new_courier_and_return_login_password()
        
        response = requests.post(
            f"{BASE_URL}{Endpoints.COURIER_LOGIN}",
            json={
                "login": courier_data[0],
                "password": courier_data[1]
            }
        )
        
        courier_id_for_deletion["id"] = response.json()["id"]
        
        assert response.status_code == 200
        assert response.json()["id"] is not None