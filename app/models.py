from pydantic import BaseModel # czyli importujemy BaseModel z pydantic
from sqlalchemy import Integer, String, Column # importujemy typy danych z SQLAlchemy
from .database import Base # importujemy bazowa klase modeli z database.py


class ItemBase(BaseModel): # tworzymy klase ItemBase dziedziczaca po BaseModel
    name: str # definiujemy atrybut name typu str
    email: str # definiujemy atrybut email typu str


class UserCreate(BaseModel): # tworzymy klase UserCreate dziedziczaca po BaseModel
    id: int # definiujemy atrybut id typu int


    class Config: # tworzymy klase Config wewnatrz UserCreate
        from_attributes = True # ustawiamy from_attributes na True, aby zezwolic na tworzenie instancji z obiektow ORM