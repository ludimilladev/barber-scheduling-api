from pydantic import BaseModel, ConfigDict, Field


class BarberBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=2, max_length=100)
    specialty: str = Field(min_length=2, max_length=50)


class BarberCreate(BarberBase):
    pass


class BarberReplace(BarberBase):
    pass


class BarberUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=2, max_length=100)
    specialty: str | None = Field(default=None, min_length=2, max_length=50)


class BarberRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    specialty: str
