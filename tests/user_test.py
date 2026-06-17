from src.user import get_user_input_data
from unittest.mock import patch


def test_func_get_user_input_data() -> None:
    """Тест функции получения данных от пользователя"""
    with patch('builtins.input', side_effect= ['Russia', '3', '12-244', '14-256']) as mock_input:
        result = get_user_input_data()
        assert result == {'country': 'Russia', 'top_n': 3, 'velocity_rate': '12-244', 'vertical_rate': '14-256'}
        assert mock_input.call_count == 4