from pydantic import BaseModel, Field


# -------------------------
# 1. 날씨 API 검증 모델
# -------------------------

class Weather(BaseModel):

    latitude: float

    longitude: float

    timezone: str



# -------------------------
# 2. 국가 API 검증 모델
# -------------------------

class Country(BaseModel):

    name: str

    capital: str

    population: int = Field(
        ge=0
    )



# -------------------------
# 3. IP API 검증 모델
# -------------------------

class IPInfo(BaseModel):

    country: str

    city: str

    timezone: str