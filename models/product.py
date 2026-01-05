from sqlmodel import SQLModel,Field
from enums.product import ProductBrand
from enums.category import CategoryEnum

class Product:
    __tablename__= 'products'
    id: int|None = Field(primary_key=True, default=None)
    name:  str
    brand: ProductBrand
    price: int
    description: str
    imageURL : str
    categoryId: CategoryEnum