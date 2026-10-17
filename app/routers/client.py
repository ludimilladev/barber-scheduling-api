from fastapi import APIRouter,status

from app.schemas.client import ClientCreate,ClientReplace,ClientUpdate,ClientRead

from app.core.database import SessionDep

from app.crud.client import (
    create_client,
    list_clients,
    get_client,
    replace_client,
    update_cliente,
    delete_client
)

router = APIRouter(tags=["Client"])

@router.get("/clients", response_model=list[ClientRead])
def get_all_clients(session:SessionDep):
    return list_clients(session)

@router.get("/clients/{client_id}")
def get_one_client(client_id:int, session:SessionDep):

    return get_client(client_id,session)

@router.post("/clients", response_model=ClientRead, status_code=201)
def post_client(data: ClientCreate, session:SessionDep):
    return create_client(data,session)

@router.put("/clients/{client_id}", response_model=ClientRead)
def put_client(client_id:int, data: ClientReplace, session:SessionDep):
    return replace_client(client_id,data,session)

@router.patch("/clients/{client_id}",response_model=ClientRead)
def patch_client(client_id:int, data: ClientUpdate, session:SessionDep):
    return update_cliente(client_id,data,session)

@router.delete("/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def del_client(client_id:int, session:SessionDep):

    delete_client(client_id,session)




