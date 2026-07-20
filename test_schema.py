import pytest

from schema import Weather, Country, IPInfo



# -------------------------
# Weather 모델 테스트
# -------------------------

def test_weather_valid():

    weather = Weather(
        latitude=37.55,
        longitude=127.0,
        timezone="Asia/Seoul"
    )

    assert weather.latitude == 37.55
    assert weather.timezone == "Asia/Seoul"



# -------------------------
# Country 모델 테스트
# -------------------------

def test_country_valid():

    country = Country(
        name="Korea (Republic of)",
        capital="Seoul",
        population=51780579
    )

    assert country.population > 0



def test_country_invalid_population():

    with pytest.raises(Exception):

        Country(
            name="Test",
            capital="Test",
            population=-100
        )



# -------------------------
# IP 모델 테스트
# -------------------------

def test_ip_valid():

    ip = IPInfo(
        country="United States",
        city="Ashburn",
        timezone="America/New_York"
    )

    assert ip.country == "United States"