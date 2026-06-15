import pandas as pd
import pytest
from unittest.mock import MagicMock, mock_open, patch
from src.files import JsonFile, CSVFile, ExcelFile
from src.errors import FileError


class TestJsonFile:

    @pytest.fixture
    def json_file(self) -> JsonFile:
        return JsonFile('data/test.json')

    def test_json_file_init(self, json_file: JsonFile) -> None:
        """Тест инициализации"""
        assert json_file.path == 'data/test.json'
        assert json_file.file_type == 'json'
        json_file.path = 'data/inf.json'
        assert json_file.path == 'data/inf.json'
        assert json_file.file_type == 'json'

    def test_json_file_init_error(self) -> None:
        """Тест ошибки при инициализации"""
        with pytest.raises(FileError) as err:
            JsonFile('data/test.csv')

        assert err.value.args[0] == "File type in path data/test.csv not supported"

    def test_json_file_read(self, mocker: MagicMock, json_file: JsonFile) -> None:
        """Тест функции чтения данных"""
        with patch('builtins.open', mock_open(read_data='{"data": "Test"}')) as file_mock:
            data = json_file.read_file()

            assert data == {'data': 'Test'}
            file_mock.assert_called_once_with('data/test.json', 'r')

    def test_json_file_write(self, mocker: MagicMock, json_file: JsonFile) -> None:

        with patch('builtins.open', mock_open(read_data='Test')) as file_mock:

            mock = mocker.patch('json.dump')
            json_file.write_file({'data': 'Test'})

            assert file_mock.call_count == 1
            mock.assert_called_once()

    def test_json_file_error(self, json_file: JsonFile) -> None:

        with pytest.raises(FileError) as err:
            json_file.read_file()

        assert err.value.args[0] == "File data/test.json not found"


class TestCSVFile:

    @pytest.fixture
    def csv_file(self) -> CSVFile:
        return CSVFile('data/test.csv')

    def test_csv_file_init(self, csv_file: CSVFile) -> None:
        """Тест функции инициализации"""
        assert csv_file.path == 'data/test.csv'
        assert csv_file.file_type == 'csv'

    def test_csv_file_init_error(self) -> None:
        """Тест ошибки инициализации"""
        with pytest.raises(FileError) as err:
            CSVFile('data/test.data')

        assert err.value.args[0] == "File type in path data/test.data not supported"

    def test_csv_file_read(self, mocker: MagicMock, csv_file: CSVFile) -> None:
        """Тест функции чтения"""
        with patch('builtins.open', mock_open(read_data="data|test")) as file_mock:

            data = csv_file.read_file()
            assert data == {'data': 'test'}
            assert file_mock.call_count == 1
            file_mock.assert_called_once()

    def test_csv_file_write(self, mocker: MagicMock, csv_file: CSVFile) -> None:
        """Тест функции записи"""
        with patch('builtins.open', mock_open(read_data='test')) as file_mock:
            mock = mocker.patch('csv.writer')
            csv_file.write_file({'data': 'test'})
            assert file_mock.call_count == 1
            mock.assert_called_once()

    def test_csv_file_error(self, mocker: MagicMock, csv_file: CSVFile) -> None:
        """Тест функции ошибки чтения"""
        with pytest.raises(FileError) as err:
            csv_file.read_file()
        assert err.value.args[0] == "File data/test.csv not found"


class TestExcelFile:
    @pytest.fixture
    def excel_file(self) -> ExcelFile:
        """Тест функция"""
        return ExcelFile('data/test.xlsx')

    def test_excel_file_init(self, excel_file: ExcelFile) -> None:
        """Тест инициализации"""
        assert excel_file.path == 'data/test.xlsx'
        assert excel_file.file_type == 'xlsx'
        excel_file.path = 'data/inf.xlsx'
        assert excel_file.path == 'data/inf.xlsx'

    def test_excel_file_init_error(self) -> None:
        """Тест ошибки при инициализации"""
        with pytest.raises(FileError) as err:
            ExcelFile('data/inf.txt')

        assert err.value.args[0] == "File type in path data/inf.txt not supported"

    def test_excel_file_read(self, excel_file: ExcelFile) -> None:
        """Тест функции чтения"""
        with patch('pandas.read_excel', return_value=pd.DataFrame({'Yes': [50, 21], 'No': [131, 2]})) as mock:
            data = excel_file.read_file()
            assert data == {'Yes': {0: 50, 1: 21}, 'No': {0: 131, 1: 2}}
            mock.assert_called_once()

    def test_excel_file_write(self, excel_file: ExcelFile) -> None:
        """Тест функции записи"""
        with patch('pandas.DataFrame.to_excel') as mock:
            excel_file.write_file({'Yes': {0: 50, 1: 21}, 'No': {0: 131, 1: 2}})
            assert mock.call_count == 1

    def test_excel_file_error(self, excel_file: ExcelFile) -> None:
        """Тест функции ошибки при чтении файла"""
        with pytest.raises(FileError) as err:
            excel_file.read_file()
            assert err.value.args[0] == "File type in path data/inf.txt not supported"