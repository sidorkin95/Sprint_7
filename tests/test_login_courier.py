import allure
import requests
from config import BASE_URL, Endpoints, LoginData, ErrorMessages


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться')
    def test_courier_can_login(self, get_courier_data):
        courier_data = get_courier_data
        assert len(courier_data) == 3
        
        login = courier_data[0]
        password = courier_data[1]
        
        login_payload = LoginData.get_valid_login_data(login, password)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 200
        assert 'id' in response.json()
        assert response.json()['id'] > 0

    @allure.title('Для авторизации нужно передать все обязательные поля')
    def test_login_requires_all_fields(self, get_courier_data):
        courier_data = get_courier_data
        login = courier_data[0]
        
        login_payload = LoginData.get_empty_password_with_login(login)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.INSUFFICIENT_DATA_FOR_LOGIN

    @allure.title('Система вернёт ошибку, если неправильно указать логин или пароль')
    def test_wrong_login_or_password_returns_error(self, get_courier_data):
        courier_data = get_courier_data
        login = courier_data[0]
        
        wrong_password_payload = LoginData.get_wrong_password(login)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=wrong_password_payload
        )
        
        assert response.status_code == 404
        assert response.json()['message'] == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title('Если логин не заполнен, запрос возвращает ошибку')
    def test_empty_login_returns_error(self):
        login_payload = LoginData.get_empty_login()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.INSUFFICIENT_DATA_FOR_LOGIN

    @allure.title('Если пароль не заполнен, запрос возвращает ошибку')
    def test_empty_password_returns_error(self):
        login_payload = LoginData.get_empty_password()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.INSUFFICIENT_DATA_FOR_LOGIN

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку')
    def test_nonexistent_user_returns_error(self):
        login_payload = LoginData.get_nonexistent_user()
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 404
        assert response.json()['message'] == ErrorMessages.ACCOUNT_NOT_FOUND

    @allure.title('Успешный запрос возвращает id')
    def test_successful_login_returns_id(self, get_courier_data):
        courier_data = get_courier_data
        login = courier_data[0]
        password = courier_data[1]
        
        login_payload = LoginData.get_valid_login_data(login, password)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.COURIER_LOGIN}',
            json=login_payload
        )
        
        assert response.status_code == 200
        assert 'id' in response.json()
        assert response.json()['id'] > 0