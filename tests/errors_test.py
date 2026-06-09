import pytest
from src import AeroplaneError


class TestErrors:

    def test_aeroplane_error(self):
        with pytest.raises(AeroplaneError) as err:
            raise AeroplaneError()
        assert str(err.value) == "Class not Aeroplane"