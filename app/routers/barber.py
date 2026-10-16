from fastapi import APIRouter, status

from app.core.database import SessionDep
from app.crud.barber import (
    create_barber,
    delete_barber,
    get_barber,
    list_barbers,
    replace_barber,
    update_barber,
)
from app.schemas.barber import BarberCreate, BarberRead, BarberReplace, BarberUpdate

router = APIRouter(tags=["Barbers"])


@router.get("/")
def home():
    return {"message": "Welcome,dude"}


@router.get("/barbers", response_model=list[BarberRead])
def get_all_barbers(session: SessionDep):
    return list_barbers(session)


@router.get("/barbers/{barber_id}", response_model=BarberRead)
def get_one_barber(barber_id: int, session: SessionDep):
    return get_barber(barber_id, session)


@router.post("/barbers", response_model=BarberRead, status_code=201)
def post_barber(barber: BarberCreate, session: SessionDep):

    return create_barber(barber, session)


@router.put("/barbers/{barber_id}", response_model=BarberRead)
def put_barber(barber_id: int, barber: BarberReplace, session: SessionDep):
    return replace_barber(barber_id, barber, session)


@router.patch("/barbers/{barber_id}", response_model=BarberRead)
def patch_barber(barber_id: int, barber: BarberUpdate, session: SessionDep):

    return update_barber(barber_id, barber, session)


@router.delete("/barbers/{barber_id}", status_code=status.HTTP_204_NO_CONTENT)
def del_barber(barber_id: int, session: SessionDep):
    delete_barber(barber_id, session)
