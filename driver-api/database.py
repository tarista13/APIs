from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select

class Driver(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    license_number: str
    status: str = 'available'