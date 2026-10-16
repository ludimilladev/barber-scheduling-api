from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///barber.db", echo=False)


def get_session():

    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
