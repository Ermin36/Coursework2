import pytest
from typing import Any
from src import Aeroplane, AeroplaneError


class TestClassAeroplane:

    @pytest.fixture
    def aeroplane1(self):
        """Первый тестовый объект класса Aeroplane"""
        return Aeroplane("Test", "America", 12.1, 144.2)

    @pytest.fixture
    def aeroplane2(self, aeroplane1):
        """Второй тестовый объект класса Aeroplane"""
        return Aeroplane('Test', "America", 11.3, 132.5)


    def test_init(self, aeroplane1):
        """Тест инициализации"""
        assert isinstance(aeroplane1, Aeroplane)
        assert aeroplane1.call_sign == "Test"
        assert aeroplane1.country == "America"
        assert aeroplane1.velocity == 12.1
        assert aeroplane1.vertical_rate == 144.2

    def test_from_dict(self):
        """Тест преобразования из dict"""
        test_data = {
            "call_sign": "Test",
            "country": "America",
            "velocity": 12.1,
            "vertical_rate": 144.2,
        }
        aeroplane1 = Aeroplane.from_dict(test_data)
        assert aeroplane1.call_sign == "Test"
        assert aeroplane1.country == "America"
        assert aeroplane1.velocity == 12.1
        assert aeroplane1.vertical_rate == 144.2

    def test_inf_type(self):
        """Тест на отработку ошибки"""
        with pytest.raises(AeroplaneError):
            Aeroplane._inf_type("Test")

    def test_eq(self, aeroplane1, aeroplane2):
        """Тест функции равенства"""
        assert aeroplane1 == aeroplane1
        assert aeroplane1 != aeroplane2

    def test_ne(self, aeroplane1, aeroplane2):
        """Тест функции неравенства"""
        assert aeroplane1 != aeroplane2
        assert not (aeroplane1 != aeroplane1)

    def test_gt(self, aeroplane1, aeroplane2):
        """Тест функции оператор >"""
        assert aeroplane1 > aeroplane2

    def test_ge(self, aeroplane1, aeroplane2):
        """Тест функции оператор >="""
        assert aeroplane1 >= aeroplane2
        assert aeroplane1 >= aeroplane1

    def test_lt(self, aeroplane1, aeroplane2):
        """Тест функции оператор <"""
        assert aeroplane2 < aeroplane1

    def test_le(self, aeroplane1, aeroplane2):
        """Тест функции оператор <="""
        assert aeroplane2 <= aeroplane1
        assert aeroplane2 <= aeroplane2