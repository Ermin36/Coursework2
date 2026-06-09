


class BaseError(Exception):

    def __init__(self, message: str | None = None, *args):
        if args:
            self.message = args[0]
        elif message:
            self.message = message
        else:
            self.message = 'Неизвестная ошибка'

    def __str__(self):
        return self.message

class AeroplaneError(BaseError):

    def __init__(self, *args):
        super().__init__("Class not Aeroplane", *args)