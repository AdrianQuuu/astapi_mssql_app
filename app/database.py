import os # pobieranie zmiennych srodowiskowych
from sqlalchemy import create_engine # polaczenie z baza danych
from sqlalchemy.orm import sessionmaker, declarative_base # tworzenie sesji i bazowej klasy modeli
from dotenv import load_dotenv # 
# ladowanie zmiennych srodowiskowych z pliku .env



load_dotenv() # ladowanie zmiennych srodowiskowych z pliku .env

DB_USER = os.getenv("DB_USER") # pobieranie zmiennych srodowiskowych
DB_PASSWORD = os.getenv("DB_PASSWORD") # pobieranie zmiennych srodowiskowych
DB_HOST = os.getenv("DB_HOST") # pobieranie zmiennych srodowiskowych
DB_NAME = os.getenv("DB_NAME")# pobieranie zmiennych srodowiskowych
DB_DRIVER = os.getenv("DB_DRIVER")# pobieranie zmiennych srodowiskowych
DATABASE_URL = ( # tworzenie URL polaczenia z baza danych
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    f"?driver={DB_DRIVER.replace(' ', '+')}" # zamiana spacji na plusy w nazwie sterownika
)


engine = create_engine(DATABASE_URL) # tworzenie silnika bazy danych
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # tworzenie fabryki sesji, czyli polaczen z baza danych

Base = declarative_base() # tworzenie bazowej klasy modeli, czyli struktur tabel w bazie danych

def get_db(): # funkcja do uzyskiwania sesji bazy danych
    db = Sessionlocal() # tworzenie nowej sesji
    try:# blok try-finally do zapewnienia zamkniecia sesji
        yield db# zwracanie sesji
    finally:# blok finally do zamkniecia sesji
        db.close()# zamykanie sesji
