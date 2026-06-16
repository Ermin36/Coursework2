import pytest
from unittest.mock import Mock, MagicMock

from src.api import API


class TestApi:

    @pytest.fixture
    def api(self) -> API:
        return API('https://nominatim.openstreetmap.org/search', 'https://opensky-network.org/api/states/all?')

    def test_get(self, mocker: MagicMock, api: API) -> None:
        """Тест функции получения данных"""
        mock_api_sky = Mock()
        mock_api_sky.status_code = 200
        mock_api_sky.json.return_value = [{'boundingbox': ['1', '2', '3', '4']}]

        mock_api_map = Mock()
        mock_api_map.status_code = 200
        mock_api_map.json.return_value = {'states': [['','Test','Canada','','','','','','',22.1,'',12.1]]}

        mock: MagicMock = mocker.patch('requests.get', side_effect=[mock_api_sky, mock_api_map])

        result = api.get('Russia')

        assert result == [{'callsign': 'Test', 'country': 'Canada', 'velocity': 22.1, 'vertical_rate': 12.1}]
        mock.assert_called()

