import allure
import requests
import pytest
from config import BASE_URL, Endpoints, OrderData


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с разными вариантами цвета')
    @pytest.mark.parametrize('color, description', [
        (["BLACK"], "только BLACK"),
        (["GREY"], "только GREY"),
        (["BLACK", "GREY"], "оба цвета"),
        ([], "пустой массив цветов"),
        (None, "без поля color")
    ])
    def test_create_order_with_different_colors(self, color, description):
        payload = OrderData.get_order_with_colors(color)
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.ORDERS}',
            json=payload
        )
        
        assert response.status_code == 201
        assert 'track' in response.json()

    @allure.title('Тело ответа содержит track')
    def test_response_contains_track(self):
        payload = OrderData.get_order_with_colors(["BLACK"])
        
        response = requests.post(
            f'{BASE_URL}{Endpoints.ORDERS}',
            json=payload
        )
        
        assert response.status_code == 201
        response_body = response.json()
        
        assert 'track' in response_body
        assert response_body['track'] is not None
        assert response_body['track'] > 0