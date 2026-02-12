from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):

 __tablename__ = "product" # especificamos el nombre de la base de datos

 id = Column(Integer, primary_key=True, index=True) # le especificamos el tipo, los modificadores y si queremos indexarlo para procesamiento mas rapido
 name = Column(String(64))
 description = Column(String(512))
 price = Column(Float)
 quantity = Column(Integer)