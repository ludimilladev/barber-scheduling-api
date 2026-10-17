from pydantic_extra_types.phone_numbers import PhoneNumberValidator
from typing import Annotated


Phone = Annotated[str, PhoneNumberValidator(
    default_region="BR",
    number_format="E164"
    
    )]