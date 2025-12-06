from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nombre = Column(String)
    empresa = Column(String)
    salario = Column(Integer)
    antiguedad = Column(String)

engine = create_engine("sqlite:///base.db", echo=True)
Session = sessionmaker(bind=engine)

def crear_tablas():
    Base.metadata.create_all(engine)
