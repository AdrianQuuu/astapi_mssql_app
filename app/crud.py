from sqlalchemy.orm import Session # import sesji bazy danych
from app import models, schemas # import modeli i schematow


def create_user(db: Session, user: schemas.UserCreate): # funkcja do tworzenia uzytkownika, sessions oznacza polaczenie z baza danych, user to dane uzytkownika zgodne ze schematem UserCreate
    db_user = models.User(name=user.name, email=user.email) # tworzenie instancji modelu User z danymi uzytkownika
    db.add(db_user) # dodawanie uzytkownika do sesji bazy danych
    db.commit() # zatwierdzanie zmian w bazie danych
    db.refresh(db_user) # odswiezanie instancji uzytkownika, aby uzyskac zaktualizowane dane (np. id)
    return db_user # zwracanie utworzonego uzytkownika


def get_user(db: Session, user_id: int): # funkcja do pobierania uzytkownika po id, sessions oznacza polaczenie z baza danych, user_id to id uzytkownika
    return db.query(models.User).filter(models.User.id == user_id).first() # zwracanie uzytkownika o podanym id

