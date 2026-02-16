from fastapi import Depends,FastAPI
from model import Product
from database import session, engine
import database_models
from utils import *

init_db()

app = FastAPI()

@app.get("/")
def greet():
    return "Hello world"

@app.get("/product")
def get_all_products(db: session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id: int, db: session = Depends(get_db)):
 db_product = db.query(database_models.Product).filter(
  database_models.Product.id == id).first() # filtra las instancias por id y retorna el primero
 if db_product:
  return db_product
 return "No product found"

@app.post("/product")
def add_product(product: Product, db: session = Depends(get_db)):
 db.add(database_models.Product(**product.model_dump()))
 db.commit()
 return product

@app.put("/product")
def update_product(id: int, product: Product, db: session = Depends(get_db)):
 db_product = db.query(database_models.Product).filter(
  database_models.Product.id == id).first() # buscamos si existee el producto
 if db_product:
   db_product.name = product.name
   db_product.description = product.description
   db_product.price = product.price
   db_product.quantity = product.quantity
   db.commit()
   return "Product updated successfully"
 return "No product found"

@app.delete("/product/{id}")
def delete_product(id : int, db: session = Depends(get_db)):
 db_product = db.query(database_models.Product).filter(
  database_models.Product.id == id).first() # buscamos si existee el producto
 if(db_product):
  db.delete(db_product)
  db.commit()
  return "Product Deleted"
 return "Product not found"