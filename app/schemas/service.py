from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ServiceBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    service_name: str = Field(min_length=2, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    duration_minutes: int = Field(gt=0)


class ServiceCreate(ServiceBase):
    pass


class ServiceReplace(ServiceBase):
    pass


class ServiceUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    service_name: str | None = Field(default=None, min_length=2, max_length=100)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    duration_minutes: int | None = Field(default=None, gt=0)


class ServiceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    service_name: str
    price: Decimal
    duration_minutes: int
