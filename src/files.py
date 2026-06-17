import csv
import json
from abc import ABC, abstractmethod

import pandas as pd

from src.errors import FileError


class BaseFile(ABC):

    def __init__(self, path: str) -> None:
        self.file_type = path.split(".")[-1]
        if not self._inf():
            raise FileError(f"File type in path {path} not supported")
        self.__file_path = path

    @abstractmethod
    def _inf(self) -> bool: ...

    @abstractmethod
    def read_file(self) -> dict: ...

    @abstractmethod
    def write_file(self, data: dict) -> None: ...

    @property
    def path(self) -> str:
        return self.__file_path

    @path.setter
    def path(self, path: str) -> None:
        self.file_type = path.split(".")[-1]
        if not self._inf():
            raise FileError(f"File type in path {path} not supported")
        self.__file_path = path


class JsonFile(BaseFile):

    def _inf(self) -> bool:
        """Функция проверки типа файла"""
        return self.file_type == "json"

    def read_file(self) -> dict:
        """
        Чтение данные из JSON файла
        :return: данные
        """

        try:
            with open(self.path, "r") as f:
                data = json.load(f)
                return dict(data)
        except FileNotFoundError:
            raise FileError(f"File {self.path} not found")

    def write_file(self, data: dict) -> None:
        """
        Запись данных в файл JSON
        :param data: данные для записи
        """
        with open(self.path, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


class CSVFile(BaseFile):
    """Класс работы с файлами CSV"""

    def _inf(self) -> bool:
        """Функция проверки типа файла"""
        return self.file_type == "csv"

    def read_file(self) -> dict:
        """
        Чтение данных из файла CSV
        :return: данные
        """

        try:
            with open(self.path, "r", newline="|") as f:
                data = csv.reader(f)
                out_data = {}
                for row in data:
                    items = row[0].split("|")
                    out_data[items[0]] = items[1]
                return dict(out_data)
        except FileNotFoundError:
            raise FileError(f"File {self.path} not found")

    def write_file(self, data: dict) -> None:
        """
        Запись данных в файл CSV
        :param data: данные
        """

        with open(self.path, "w", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter="|")
            for key, value in data.items():
                writer.writerow([key, value])


class ExcelFile(BaseFile):
    """Класс работы с файлами Excel (xlsx)"""

    def _inf(self) -> bool:
        """Функция проверки типа файла"""
        return self.file_type == "xlsx"

    def read_file(self) -> dict:
        """
        Чтение данных из файла Excel
        :return: данные
        """
        try:
            file = pd.read_excel(self.path)
            data = file.to_dict()
            return dict(data)
        except FileNotFoundError:
            raise FileError(f"File {self.path} not found")

    def write_file(self, data: dict) -> None:
        """
        Запись данных в Excel
        :param data: данные для записи
        """
        file_data = pd.DataFrame.from_dict(data)
        file_data.to_excel(self.path)
