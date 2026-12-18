from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine, select

from models import Driver

# Where is the database?
sqlite_file_name = 'transportation.db'
sqlite_url = f"sqlite:///{sqlite_file_name}"

# How do we connect to it? (One engine for the whole app)
connect_args = {"check_same_thread" : False}
engine = create_engine(sqlite_url, connect_args=connect_args, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]