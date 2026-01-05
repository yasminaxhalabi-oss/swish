from sqlmodel import SQLModel, Field
class NewCartRequest(SQLModel):
    is_paid: bool 
    customer_name: str

class CartProductRequest(SQLModel):
    product_id: int 
    cart_id: int 
    quantity: int    