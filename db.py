from sqlmodel import create_engine

DATABASE_URL= "postgresql://postgres:ya040501108@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)