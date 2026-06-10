import pytest
from src import AeroplaneError, StatusCodeError


class TestErrors:

    def test_aeroplane_error(self) -> None:
        with pytest.raises(AeroplaneError) as err:
            raise AeroplaneError()
        assert str(err.value) == "Class not Aeroplane"

    def test_status_error(self) -> None:
        with pytest.raises(StatusCodeError) as err:
            raise StatusCodeError()
        assert str(err.value) == "The request code failed"