import pytest

from appSushi.ClassSushi.ClassSushi import make_sushi, SushiErrorException, TooFewRiceSushiError, TooMuchRiceSushiError


def test_09_make_sushi(sushi_test_data):
    print(*sushi_test_data)
    assert make_sushi(*sushi_test_data[3]) == 'Ваш заказ: yamato готов.'
    with pytest.raises(SushiErrorException):
        make_sushi(*sushi_test_data[0])
    with pytest.raises(TooFewRiceSushiError):
        make_sushi(*sushi_test_data[1])
    with pytest.raises(TooMuchRiceSushiError):
        make_sushi(*sushi_test_data[2])
