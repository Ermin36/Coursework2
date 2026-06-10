from abc import ABC, abstractmethod
from typing import Any

from .errors import AeroplaneError


class BaseAeroplane(ABC):
    """Базовый класс Aeroplane"""

    def __init__(self, call_sign: str, country: str, velocity: float, vertical_rate: float):
        self.call_sign = call_sign
        self.country = country
        self.velocity = velocity
        self.vertical_rate = vertical_rate

    @classmethod
    @abstractmethod
    def from_dict(cls, aeroplane: dict) -> "BaseAeroplane": ...


class Aeroplane(BaseAeroplane):
    """Класс самолёта"""

    @classmethod
    def from_dict(cls, aeroplane: dict) -> "Aeroplane":
        """
        Преобразование данных из dict
        :param aeroplane: словарь
        :return: класс Aeroplane
        """
        return cls(**aeroplane)

    @staticmethod
    def _inf_type(other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            raise AeroplaneError()
        return True

    def __eq__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) == (other.vertical_rate, other.velocity)

    def __ne__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) != (other.vertical_rate, other.velocity)

    def __gt__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) > (other.vertical_rate, other.velocity)

    def __ge__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) >= (other.vertical_rate, other.velocity)

    def __lt__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) < (other.vertical_rate, other.velocity)

    def __le__(self, other: "Aeroplane") -> bool:
        self._inf_type(other)
        return (self.vertical_rate, self.velocity) <= (other.vertical_rate, other.velocity)