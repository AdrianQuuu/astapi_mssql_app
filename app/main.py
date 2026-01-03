from fastapi import Depends, FastAPI # import FastAPI framework
from sqlalchemy import Engine
from sqlalchemy.orm import Session # import sesji bazy danych
from .database import Base, get_db, engine # import funkcji do uzyskiwania sesji bazy danych
from app import schemas, crud # import schematow i operacji CRUD
from app.database import engine, Base, get_db # import silnika bazy danych, bazowej klasy modeli i funkcji do uzyskiwania sesji bazy danych

Base.metadata.create_all(bind=engine)  # tworzenie wszystkich tabel w bazie danych na podstawie zdefiniowanych modeli


app = FastAPI()  # tworzenie instancji aplikacji FastAPI

@app.post("/users", response_model=schemas.UserRead) # definiowanie endpointu do tworzenia uzytkownika
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)): # funkcja do tworzenia uzytkownika, user to dane uzytkownika zgodne ze schematem UserCreate, db to sesja bazy danych
    return crud.create_user(db=db, user=user) # wywolanie funkcji do tworzenia uzytkownika z modułu crud

@app.get("/users", response_model = list[schemas.UserRead]) # definiowanie endpointu do pobierania uzytkownikow
def read_users(db: Session = Depends(get_db)): # funkcja do pobierania uzytkownikow, db to sesja bazy danych
    return crud.get_user(db=db) # wywolanie funkcji do pobierania uzytkownikow z modułu crud