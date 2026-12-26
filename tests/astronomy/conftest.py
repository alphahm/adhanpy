import pytest
from adhanpy.data.Coordinates import Coordinates


@pytest.fixture
def raleigh_coordinates():
    # Raleigh, North Carolina
    return Coordinates(35 + 47.0 / 60.0, -78 - 39.0 / 60.0)


@pytest.fixture
def hawaii_coordinates():
    # Kukuihaele, Hawaii
    return Coordinates(20 + 7.0 / 60.0, -155.0 - 34.0 / 60.0)
