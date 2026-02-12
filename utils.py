from database import session, engine
import database_models
from model import Product

products = [
        Product(id=1, name="Phone", description="budget phone", price=99, quantity=100),
        Product(id=2, name="Laptop", description="gaming laptop", price=800, quantity=42),
        Product(id=3, name="Hair Dryer",description="a normal haird dryer", price=49.99,quantity=70)
        ]

def init_db():
 db = session()
 database_models.Base.metadata.create_all(bind=engine) # Crea la base de datos si no existe.
 count = db.query(database_models.Product).count() # retorna la cantidad de instancias
 print(f"Iniciando base de datos con {count} elementos.")
 if count == 0: # comprobamos que estaba vacía
  print("Esta vacio, creando los elementos")
  for product in products:
   db.add(database_models.Product(**product.model_dump())) # Modelo pydantic a modelo de base de datos y lo añadimos en la base de datos.
   db.commit()

def get_db():
 db = session()
 try:
  yield db
 finally:
  db.close()