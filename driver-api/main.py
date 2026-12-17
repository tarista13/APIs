from fastapi import Depends, FastAPI, HTTPException, Query
from models import Driver


app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])

"""
POST
1. Driver
2. Dispatcher
3. Truck
4. Deliverie
5. Location
"""

@app.post("/drivers/")
def create_driver(driver: Driver, session: SessionDep) -> Driver:
    session.add(driver)
    session.commit()
    session.refresh(driver)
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