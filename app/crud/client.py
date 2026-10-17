from sqlalchemy.orm import Session
from sqlalchemy import select
from app.schemas.client import ClientCreate,ClientReplace,ClientUpdate
from app.models.client import Client
from fastapi import HTTPException, status



def create_client(data:ClientCreate, session:Session):

    client = Client(**data.model_dump())

    client.client_name = data.client_name
    client.phone = data.phone

    session.add(client)
    session.commit()
    session.refresh(client)

    return client

def list_clients(session:Session):

    return session.scalars(select(Client)).all()

def get_client(client_id: int, session:Session):

    client = session.get(Client, client_id)

    if client is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found"
        )

    return client

def replace_client(client_id:int, data:ClientReplace, session:Session):

    client = get_client(client_id,session)

    client.client_name = data.client_name
    client.phone = data.phone

    session.commit()
    session.refresh(client)

    return client

def update_cliente(client_id:int, data: ClientUpdate, session:Session):

    client = get_client(client_id,session)
    changes = data.model_dump(exclude_unset=True, exclude_none=True)

    for field, value in changes.items():
        setattr(client,field,value)

    session.commit()
    session.refresh(client)

    return client

def delete_client(client_id:int, session:Session):

    client = get_client(client_id,session)

    session.delete(client)
    session.commit()
    
