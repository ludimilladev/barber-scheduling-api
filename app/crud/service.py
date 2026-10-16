from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.service import Service
from app.schemas.service import ServiceCreate, ServiceReplace, ServiceUpdate


def create_service(data: ServiceCreate, session: Session):

    service = Service(**data.model_dump())

    session.add(service)
    session.commit()
    session.refresh(service)

    return service


def list_services(session: Session):

    return session.scalars(select(Service)).all()


def get_service(service_id: int, session: Session):

    service = session.get(Service, service_id)

    if service is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Service not found"
        )
    return service


def replace_service(service_id: int, data: ServiceReplace, session: Session):

    service = get_service(service_id, session)

    service.service_name = data.service_name
    service.price = data.price
    service.duration_minutes = data.duration_minutes

    session.commit()
    session.refresh(service)

    return service


def update_service(service_id: int, data: ServiceUpdate, session: Session):

    service = get_service(service_id, session)

    changes = data.model_dump(exclude_unset=True, exclude_none=True)

    for field, value in changes.items():
        setattr(service, field, value)

    session.commit()
    session.refresh(service)
    return service


def delete_service(service_id: int, session: Session):

    service = get_service(service_id, session)

    session.delete(service)
    session.commit()
