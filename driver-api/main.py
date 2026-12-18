from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import select
from database import create_db_and_tables, SessionDep
from models import Driver


app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])

"""
POST
1. Driver
2. Dispatcher
3. Truck
4. Delivery
5. Location
"""

@app.post("/drivers/")
def create_driver(driver: Driver, session: SessionDep) -> Driver:
    session.add(driver)
    session.commit()
    session.refresh(driver)
    return driver

@app.get("/drivers/")
def read_drivers(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Driver]:
    drivers = session.exec(select(Driver).offset(offset).limit(limit)).all()
    return drivers

@app.get("/drivers/{driver_id}")
def read_driver(driver_id: int, session: SessionDep) -> Driver:
    driver = session.get(Driver, driver_id)
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    return driver

"""
GET
- Drivers
    1. All Drivers
    2. Driver based on ID

- Dispatchers
    1. All Dispatchers
    2. Dispatcher by ID

- Trucks
    1. All Trucks
    2. Truck by ID

- Deliveries
    1. All Deliveries
    2. Delivery by ID
    3. Delivery by Dispatcher
    4. Delivery by Driver
    5. Delivery by Source Location
    6. Delivery by Destination Location

- Locations
    1. All Locations
    2. Locatiion by ID
"""

"""
PUT
"""

"""
PATCH
"""

"""
DELETE

"""