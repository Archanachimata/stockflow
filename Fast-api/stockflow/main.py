from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product

from database import sessionLocal,engine
import database_model
from sqlalchemy.orm import session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ['http://localhost:3000'],
    allow_methods = ['*']
)
database_model.Base.metadata.create_all(bind=engine)


products = [
    Product(id=1, name='phone', description='budget phone', price=99, quantity=10),
    Product(id=2, name='laptop', description='entry level laptop', price=499, quantity=5),
    Product(id=3, name='tablet', description='android tablet', price=199, quantity=8),
    Product(id=6, name='smartwatch', description='fitness smartwatch', price=149, quantity=15),
   ]

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = sessionLocal()
    count = db.query(database_model.Product).count
    if count == 0 :
        for product in products:
            db.add(database_model.Product(**product.model_dump()))

        db.commit()

init_db()

@app.get("/")
def greet():
    return 'Hello world'

@app.get('/products')
def get_all_products(db:session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products

@app.get('/product/{id}')
def get_product_by_id(id:int,db:session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_product:
        return db_product
    return 'Product not Found'

@app.post('/products')
def add_product(product:Product,db:session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put('/products/{id}')
def update_product(id:int,product:Product,db:session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description 
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return 'Updated successfully'
    else:
        return 'Product Not found'

@app.delete('/products/{id}')
def delete_product(id:int,db:session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Deleted successfully"
    else:
        return 'Product Not Found'