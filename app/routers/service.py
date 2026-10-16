from fastapi import APIRouter, status

from app.core.database import SessionDep
from app.crud.service import (
    create_service,
    delete_service,
    get_service,
    list_services,
    replace_service,
    update_service,
)
from app.schemas.service import (
    ServiceCreate,
    ServiceRead,
    ServiceReplace,
    ServiceUpdate,
)

router = APIRouter(tags=["Services"])


@router.get("/services", response_model=list[ServiceRead])
def get_all_services(session: SessionDep):

    return list_services(session)


@router.get("/services/{service_id}", response_model=ServiceRead)
def get_one_service(service_id: int, session: SessionDep):

    return get_service(service_id, session)


@router.post("/services", response_model=ServiceRead, status_code=201)
def post_service(data: ServiceCreate, session: SessionDep):

    return create_service(data, session)


@router.put("/services/{service_id}", response_model=ServiceRead)
def put_service(service_id: int, data: ServiceReplace, session: SessionDep):

    return replace_service(service_id, data, session)


@router.patch("/services/{service_id}", response_model=ServiceRead)
def patch_service(service_id: int, data: ServiceUpdate, session: SessionDep):

    return update_service(service_id, data, session)


@router.delete("/services/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def del_service(service_id: int, session: SessionDep):

    delete_service(service_id, session)
