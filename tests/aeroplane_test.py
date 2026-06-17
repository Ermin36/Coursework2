import pytest
from src.aeroplane import Aeroplane, AeroplaneError, Aeroplanes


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

    def test_inf_type(self):
        """Тест на отработку ошибки"""
        with pytest.raises(AeroplaneError):
            _ = Aeroplane('Test', 'America', 12.1, 144.2) >= 'Test'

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


class TestClassAeroplanes:

    @pytest.fixture
    def data(self) -> list[dict]:
        return [
            {'callsign': 'test', 'country': 'Main', 'velocity': 12.1, 'vertical_rate': 144.2},
            {'callsign': 'tek', 'country': 'Russia', 'velocity': 32.1, 'vertical_rate': 131.2},
            {'callsign': 'Deck', 'country': 'Main', 'velocity': 44.2, 'vertical_rate': 122.5},
            {'callsign': 'stack', 'country': 'Main', 'velocity': 9.2, 'vertical_rate': 115.1}
        ]

    @pytest.fixture
    def aeroplanes(self, data) -> Aeroplanes:
        data_out = Aeroplanes()
        data_out.from_list_dict(data)
        return data_out

    def test_init(self, aeroplanes) -> None:
        """Тест функции инициализации"""
        assert isinstance(aeroplanes, Aeroplanes)
        assert len(aeroplanes.aeroplanes) == 4
        assert isinstance(aeroplanes.aeroplanes[0], Aeroplane)
        assert aeroplanes.count == 4

    def test_from_list_dict(self) -> None:
        """Тест функции преобразования данных из словаря"""
        _aeroplanes = Aeroplanes()
        _aeroplanes.from_list_dict([{'country': 'Main', 'velocity': 12.1, 'vertical_rate': 144.2},])
        assert len(_aeroplanes.aeroplanes) == 1
        assert isinstance(_aeroplanes.aeroplanes[0], Aeroplane)
        assert _aeroplanes.aeroplanes[0].call_sign == ''
        assert _aeroplanes.aeroplanes[0].country == 'Main'

    @pytest.mark.parametrize('vel_rate, ver_rate, count', [
        ('0-11', '5-200', 1),
        ('11-100', '0-200', 3),
        ('0-50', '120-140', 2),
        ('10-40', '125-140', 1)
    ])
    def test_sort(self, aeroplanes, vel_rate, ver_rate, count) -> None:
        """Тест функции сортировки"""
        aeroplanes.sort(vel_rate, ver_rate)
        assert aeroplanes.count == count

    def test_aeroplanes(self, aeroplanes) -> None:
        """Тест получения списка Aeroplane"""
        assert len(aeroplanes.aeroplanes) == 4

    def test_count(self, aeroplanes) -> None:
        """Тест получения количества Aeroplane"""
        assert aeroplanes.count == 4
