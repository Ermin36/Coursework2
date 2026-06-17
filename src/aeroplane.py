from abc import ABC
from typing import Any

from .errors import AeroplaneError


class BaseAeroplane(ABC):
    """Базовый класс Aeroplane"""

    def __init__(self, call_sign: str, country: str, velocity: float, vertical_rate: float):
        """
        :param call_sign: позывной
        :param country: страна
        :param velocity: скорость
        :param vertical_rate: вертикальная скорость
        """
        self.call_sign = call_sign or ""
        self.country = country or ""
        self.velocity = velocity or 0.0
        self.vertical_rate = vertical_rate or 0.0

    def __str__(self) -> str:
        return (
            f"Позывной: {self.call_sign}\nСтрана: {self.country}\n"
            f"Скорость: {self.velocity}\nВертикальная скорость: {self.vertical_rate}"
        )


class Aeroplane(BaseAeroplane):
    """Класс Aeroplane"""

    def __init__(self, call_sign: str, country: str, velocity: float, vertical_rate: float) -> None:
        """:param call_sign: позывной
        :param country: страна
        :param velocity: скорость
        :param vertical_rate: вертикальная скорость
        """
        super().__init__(call_sign, country, velocity, vertical_rate)

    @staticmethod
    def __inf_type(other: Any) -> None:
        if not isinstance(other, Aeroplane):
            raise AeroplaneError()

    def __eq__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) == (other.vertical_rate, other.velocity)

    def __ne__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) != (other.vertical_rate, other.velocity)

    def __gt__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) > (other.vertical_rate, other.velocity)

    def __ge__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) >= (other.vertical_rate, other.velocity)

    def __lt__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) < (other.vertical_rate, other.velocity)

    def __le__(self, other: Any) -> bool:
        self.__inf_type(other)
        return (self.vertical_rate, self.velocity) <= (other.vertical_rate, other.velocity)


class Aeroplanes:
    """Класс управления списком Aeroplane"""

    def __init__(self) -> None:
        self.__aeroplanes: list[BaseAeroplane] = []

    def from_list_dict(self, aeroplane_list: list[dict]) -> None:
        """
        Преобразует список в Aeroplane
        :param aeroplane_list: список данных
        :return: None
        """
        for aeroplane_data in aeroplane_list:
            aeroplane = Aeroplane(
                aeroplane_data.get("callsign", ""),
                aeroplane_data.get("country", ""),
                aeroplane_data.get("velocity", 0.0),
                aeroplane_data.get("vertical_rate", 0.0),
            )
            self.__aeroplanes.append(aeroplane)

    def sort(self, velocity_rate: str, vertical_rate: str) -> None:
        """
        Сортировка по скорости
        :param velocity_rate: диапазон по горизонтали. Пример: {0-100}
        :param vertical_rate: диапазон по вертикали. Пример: {0-100}
        :return: отсортированный список
        """
        if len(vertical_rate.split("-")) != 2:
            raise ValueError("Данных vertical_rate должно быть 2")
        if len(velocity_rate.split("-")) != 2:
            raise ValueError("Данных velocity_rate должно быть 2")

        int_velocity_rate: list[float] = [float(i) or 0.0 for i in velocity_rate.split("-")]
        int_vertical_rate: list[float] = [float(i) or 0.0 for i in vertical_rate.split("-")]

        self.__aeroplanes = [
            i
            for i in self.__aeroplanes
            if (int_vertical_rate[0] <= (i.vertical_rate or 0) <= int_vertical_rate[1])
            and (int_velocity_rate[0] <= (i.velocity or 0) <= int_velocity_rate[1])
        ]

    def get_top_aeroplanes(self, count: int = 1) -> list[BaseAeroplane]:
        """Топ пяти самолётов по требованию"""
        return self.__aeroplanes[:count]

    @property
    def aeroplanes(self) -> list[BaseAeroplane]:
        return self.__aeroplanes

    @property
    def count(self) -> int:
        return len(self.__aeroplanes)
