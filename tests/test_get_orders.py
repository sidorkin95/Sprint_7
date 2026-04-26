import allure
import requests
from data import BASE_URL, Endpoints

@allure.feature('Список заказов')
class TestGetOrdersList:

    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_list_returns_orders(self):
        response = requests.get(f"{BASE_URL}{Endpoints.ORDERS}")
        
        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)
        assert "orders" in response.json()
        assert "pageInfo" in response.json()
        assert "availableStations" in response.json()