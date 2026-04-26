import pytest
import requests
from data import BASE_URL, Endpoints

# Фикстура для хранения id курьера и удаления его после теста
@pytest.fixture
def courier_id_for_deletion():
    
    id_storage = {"id": None}
    yield id_storage
    if id_storage["id"]:
        
        requests.delete(f"{BASE_URL}{Endpoints.courier_by_id(id_storage['id'])}")