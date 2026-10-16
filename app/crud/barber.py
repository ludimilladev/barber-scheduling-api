from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.barber import Barber
from app.schemas.barber import BarberCreate, BarberReplace, BarberUpdate


# CREATE A NEW BARBER
def create_barber(data: BarberCreate, session: Session):

    barber = Barber(**data.model_dump())  # transaforma o schema em dict e cria o model

    session.add(barber)
    session.commit()
    session.refresh(barber)  # pega o id gerado pelo banco

    return barber


# GET ALL BARBERS
def list_barbers(session: Session):

    return session.scalars(select(Barber)).all()


# GET ONE BARBER
def get_barber(barber_id: int, session: Session):

    barber = session.get(Barber, barber_id)

    if barber is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Barber not found"
        )

    return barber


# UPDATE A BARBER
def replace_barber(barber_id: int, data: BarberReplace, session: Session):

    barber = get_barber(barber_id, session)

    barber.name = data.name
    barber.specialty = data.specialty
    session.commit()
    session.refresh(barber)

    return barber


# UPDATE WITH PATCH


def update_barber(barber_id: int, data: BarberUpdate, session: Session):

    barber = get_barber(barber_id, session)
    changes = data.model_dump(exclude_unset=True, exclude_none=True)

    for field, value in changes.items():
        setattr(barber, field, value)

    session.commit()
    session.refresh(barber)
    session.commit()

    return barber


# DELETE A BARBER
def delete_barber(barber_id: int, session: Session):

    barber = get_barber(barber_id, session)

    session.delete(barber)
    session.commit()
