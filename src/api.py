from abc import ABC, abstractmethod

import requests
from requests import Response

from src.errors import StatusCodeError


class BaseApi(ABC):

    def __init__(self, api_sky: str, api_map_aeroplane: str):
        self.api_sky = api_sky
        self.api_map_aeroplane = api_map_aeroplane

    @abstractmethod
    def _connect(self, country: str) -> Response: ...

    @abstractmethod
    def get(self, country: str) -> list[dict]: ...


class API(BaseApi):

    def _connect(self, country: str) -> Response:

        # Получаем данные карты
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }
        params_nominatim = {
            "country": country if country else "",
            "format": "json",
            "limit": "1",
        }
        response = requests.get(self.api_sky, params=params_nominatim, headers=headers_nominatim)
        if response.status_code != 200:
            raise StatusCodeError("Статус запроса к MapAPI (", country, "):", response.status_code)
        data = response.json()

        # Получаем данные самолётов
        geo_coordinates = data[0].get("boundingbox")
        params = {
            "lamin": geo_coordinates[0],
            "lamax": geo_coordinates[1],
            "lomin": geo_coordinates[2],
            "lomax": geo_coordinates[3],
        }

        response = requests.get(url=self.api_map_aeroplane, params=params)
        if response.status_code != 200:
            raise StatusCodeError("Статус заппроса к SkyAPI:", response.status_code)

        return response

    def get(self, country: str) -> list[dict]:
        data = self._connect(country)
        data_list = data.json()
        return [
            {"callsign": item[1], "country": item[2], "velocity": item[9], "vertical_rate": item[11]}
            for item in data_list.get("states", [])
        ]
