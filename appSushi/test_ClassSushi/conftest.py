import pytest

@pytest.fixture
def sushi_test_data():
    menu = ['california', 'philadelphia', 'yamato']
    orders_matrix = [
        [menu, 'bismark', 70],
        [menu, 'california', 40],
        [menu, 'philadelphia', 110],
        [menu, 'yamato', 70]
    ]
    return orders_matrix