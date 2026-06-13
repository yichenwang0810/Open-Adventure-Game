import src.web as web
from src.game import Game


def setup_function():
    web.game = Game()


def test_index_page_loads():
    client = web.app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'Open Adventure Game' in response.data


def test_command_endpoint():
    client = web.app.test_client()
    response = client.post('/command', json={'command': 'look'})
    assert response.status_code == 200
    data = response.get_json()
    assert 'Village Square' in data['output']
    assert data['location'] == 'village_square'
