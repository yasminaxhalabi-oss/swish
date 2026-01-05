from fastapi import APIRouter
from sqlmodel import select, Session
from db import engine
from models.category import Category
router = APIRouter()

@router.get("/")
def get_categories():
    with Session (engine) as session:
        statement = select(Category)
        result =session.exec(statement).all()
        return result