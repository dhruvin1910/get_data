import os
from fastapi import APIRouter, Depends,Query
from sqlalchemy.orm import  Session
from app.database.db import get_db
from app.database.models.model import Product  
import requests                            
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv

from app.services.product_service import store_products
from app.services.rapidapi_service import fetch_products_from_rapidapi



router = APIRouter()


load_dotenv()


# Fetch products from RapidAPI and store in database
@router.get("/fetch-products")
def fetch_products(db: Session = Depends(get_db)):
    products = fetch_products_from_rapidapi("Phone")

    inserted = store_products(db, products)

    return {
        "message": "Products stored successfully",
        "inserted_products": inserted
    }

# Get all stored products

@router.get("/products")
def get_products(db: Session = Depends(get_db)):

    products = db.query(Product).all()

    return products


# Get single product using ASIN
@router.get("/products/{asin}")
def get_product_by_asin(asin: str, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.asin == asin).first()

    if not product:
        return {"message": "Product not found"}

    return product

@router.post("/search{query}")
def search_products(query: str, db: Session = Depends(get_db)):
    products = fetch_products_from_rapidapi(query)

    inserted = store_products(db, products)

    return {
        "message": "Search completed",
        "inserted_products": inserted
    }

@router.put("/remove-product/{asin}")
def remove_product(asin: str, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.asin == asin).first()

    if not product:
        return {"message": "Product not found"}

    db.delete(product)
    db.commit()

    return {"message": "Product removed successfully"}