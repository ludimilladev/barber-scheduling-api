from pydantic import BaseModel, ConfigDict, Field
from app.schemas.types.phone import Phone

class ClientBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    client_name: str = Field(min_length=2, max_length=100)
    phone: Phone

class ClientCreate(ClientBase):
    pass
    

class ClientReplace(ClientBase):
    pass

class ClientUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    client_name: str | None = Field(default=None, min_length=2, max_length=100)
    phone: Phone | None = None


class ClientRead(BaseModel):

    model_config = ConfigDict(from_attributes=True)
    
    id:int
    client_name: str
    phone: Phone