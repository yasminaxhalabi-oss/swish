from sqlmodel import SQLModel, Field

class Category(SQLModel, table=True):
    __tablename__="categories"
    id: int = Field(primary_key=True,default=None)
    name: str