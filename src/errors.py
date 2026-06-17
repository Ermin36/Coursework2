from typing import Any


class BaseError(Exception):

    def __init__(self, message: str | None = None, *args: Any) -> None:
        if args:
            self.message = " ".join(*args)
        elif message:
            self.message = message
        else:
            self.message = "Неизвестная ошибка"

    def __str__(self) -> str:
        return self.message


class AeroplaneError(BaseError):

    def __init__(self, *args: Any) -> None:
        super().__init__("Class not Aeroplane", *args)


class StatusCodeError(BaseError):

    def __init__(self, *args: Any) -> None:
        super().__init__("The request code failed", *args)


class FileError(BaseError):

    def __init__(self, *args: Any) -> None:
        super().__init__("File not found", *args)
