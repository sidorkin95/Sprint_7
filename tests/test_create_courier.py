import allure
import requests
import pytest
import json
from config import BASE_URL, Endpoints, CourierData, ErrorMessages, Headers


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, get_courier_data):
        courier_data = get_courier_data
        assert len(courier_data) == 3

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_cannot_create_duplicate_courier(self, get_courier_data):
        courier_data1 = get_courier_data
        login = courier_data1[0]
        password = courier_data1[1]
        first_name = courier_data1[2]
        
        duplicate_payload = CourierData.get_duplicate_courier_data(login, password, first_name)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(duplicate_payload),
            headers=Headers.JSON
        )
        
        assert response.status_code != 201

    @allure.title('Чтобы создать курьера, нужно передать все обязательные поля')
    def test_required_fields_needed(self):
        payload = CourierData.get_valid_courier_data()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(payload),
            headers=Headers.JSON
        )
        
        assert response.status_code == 201
        assert response.json()['ok'] == True

    @allure.title('Запрос возвращает правильный код ответа при успешном создании')
    def test_success_response_code(self):
        payload = CourierData.get_valid_courier_data()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(payload),
            headers=Headers.JSON
        )
        
        assert response.status_code == 201

    @allure.title('Успешный запрос возвращает "ok": true')
    def test_success_response_body(self):
        payload = CourierData.get_valid_courier_data()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(payload),
            headers=Headers.JSON
        )
        
        assert response.status_code == 201
        assert response.json()['ok'] == True

    @allure.title('Если одного из полей нет, запрос возвращает ошибку')
    @pytest.mark.parametrize('test_data,missing_field', [
        (CourierData.get_courier_without_password(), "password"),
        (CourierData.get_courier_without_login(), "login")
    ])
    def test_missing_field_returns_error(self, test_data, missing_field):
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(test_data),
            headers=Headers.JSON
        )
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.INSUFFICIENT_DATA

    @allure.title('Если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_duplicate_login_error(self, get_courier_data):
        courier_data1 = get_courier_data
        assert len(courier_data1) == 3
        
        duplicate_login_payload = {
            "login": courier_data1[0],
            "password": "different_password",
            "firstName": "Different Name"
        }
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER}',
            data=json.dumps(duplicate_login_payload),
            headers=Headers.JSON
        )
        
        assert response.status_code == 409
        assert response.json()['message'] == ErrorMessages.LOGIN_ALREADY_USED