from pydantic import BaseModel
from enums.product import ProductBrand
from enums.category import CategoryEnum
# class NewProduct(BaseModel):
#     name: str 
#     description: str 
#     price: int 
#     category: int 
#     quantity: int 
#     image: str |None = None

# class ProductUpdate(BaseModel):
#     name: str | None = None
#     description: str | None = None
#     price: int | None = None
#     category: int | None = None
#     quantity: int | None = None
#     image: str |None = None 

CreateProduct = {
    "name": str,
    "brand": ProductBrand,
    "category": CategoryEnum,
    "price": int,
    "description": str,
    "image_url": str,
}