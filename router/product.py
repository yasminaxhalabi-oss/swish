from unicodedata import category
from fastapi import APIRouter, HTTPException, Path ,Query
from db import engine
from sqlmodel import Session,text,select
from typing import Annotated
from schemas.product import NewProduct,ProductUpdate
from db import engine
from models.product import Product
from fastapi.responses import JSONResponse, Response 



router = APIRouter()



@router.get("/")
def get_products():
    with Session(engine) as session:
        statement = select(Product)
        results = session.exec(statement).all()
        return results

    
@router.get("/{id}")
def get_product_by_id(id:Annotated[int, Path()]):
    print("in route")
    with Session(engine) as session:
        product = session.get(Product, id)
        if not product:
            raise HTTPException(status_code= 404, detail="This product dous not exist")
        return product
        


@router.post("/")
def add_product(product_req: NewProduct):
    with Session(engine) as session:
        product_req_dictionary = product_req.model_dump()
        product = Product(**product_req_dictionary)
        session.add(product)
        session.commit()
        session.refresh(product)
        return product
    
@router.put("/{id}")
def update_product(id:int, product_update: ProductUpdate):
    with Session(engine) as session:
        product_update_dict = product_update.model_dump(exclude_none=True)
        product = session.get(Product,id)
        if not product:
            raise HTTPException(status_code=404, detail="this product does not exist")
        for key, value in product_update_dict.items():
            setattr(product,key,value) 
        session.commit()
        session.refresh(product)
        return JSONResponse (status_code=200, content=product.model_dump())
        
@router.delete("/{id}")
def delete_product(id:int):
    with Session (engine) as session:
        product = session.get(Product,id) 
        session.delete(product)
        session.commit()
        return Response(status_code= 204)       
