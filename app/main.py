from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, crud
from .database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Service API", version="1.0.0")

@app.post("/clients/", response_model=schemas.ClientOut, status_code=status.HTTP_201_CREATED)
def create_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    existing = crud.get_client_by_email(db, client.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    db_client = crud.create_client(db, client)
    return db_client

@app.get("/clients/", response_model=List[schemas.ClientOut])
def list_clients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_clients(db, skip=skip, limit=limit)

@app.get("/clients/{client_id}", response_model=schemas.ClientOut)
def get_client(client_id: int, db: Session = Depends(get_db)):
    db_client = crud.get_client(db, client_id)
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return db_client

@app.put("/clients/{client_id}", response_model=schemas.ClientOut)
def update_client(client_id: int, updates: schemas.ClientUpdate, db: Session = Depends(get_db)):
    db_client = crud.get_client(db, client_id)
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    if updates.email:
        other = crud.get_client_by_email(db, updates.email)
        if other and other.id != client_id:
            raise HTTPException(status_code=400, detail="Email já em uso por outro cliente")
    updated = crud.update_client(db, db_client, updates)
    return updated

@app.delete("/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(client_id: int, db: Session = Depends(get_db)):
    db_client = crud.get_client(db, client_id)
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    crud.delete_client(db, db_client)
    return None
