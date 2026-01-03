from pydantic import BaseModel # czyli importujemy BaseModel z pydantic

class UserCreate(BaseModel): # tworzymy klase UserCreate dziedziczaca po BaseModel
    name: str # definiujemy atrybut name typu str
    email: str # definiujemy atrybut email typu str

class UserRead(BaseModel): # tworzymy klase UserRead dziedziczaca po BaseModel
    id: int # definiujemy atrybut id typu int

    class Config: # tworzymy klase Config wewnatrz UserRead
        from_attributes = True # ustawiamy from_attributes na True, aby zezwolic na tworzenie instancji z obiektow ORM