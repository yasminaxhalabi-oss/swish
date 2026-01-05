from sqlmodel import SQLModel, Field
class Cart(SQLModel, table=True):
    __tablename__="carts"
    id: int=Field(primary_key=True, default=None)
    is_paid: bool 
    customer_name: str

class CartProduct(SQLModel, table=True):
    __tablename__= "cart_product"
    id: int = Field(primary_key=True, default=None)
    product_id: int 
    cart_id: int 
    quantity: int     