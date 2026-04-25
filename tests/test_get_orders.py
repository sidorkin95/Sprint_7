import allure
import requests
from config import BASE_URL, Endpoints


@allure.feature('Получение списка заказов')
class TestGetOrders:

    @allure.title('В тело ответа возвращается список заказов')
    def test_orders_response_contains_orders_list(self):
        response = requests.get(f'{BASE_URL}{Endpoints.ORDERS_LIST}')
        
        assert response.status_code == 200
        
        response_body = response.json()
        
        assert 'orders' in response_body
        assert len(response_body['orders']) > 0
        
        if len(response_body['orders']) > 0:
            first_order = response_body['orders'][0]
            assert 'id' in first_order
            assert 'track' in first_order
            assert 'status' in first_order