from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import select
from database import create_db_and_tables, SessionDep
from models import Delivery, Dispatcher, Driver, Location, Truck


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

@app.post("/dispatchers/")
def create_dispatcher(dispatcher: Dispatcher, session: SessionDep) -> Dispatcher:
    session.add(dispatcher)
    session.commit()
    session.refresh(dispatcher)
    return dispatcher

@app.get("/dispatchers/")
def read_dispatchers(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Dispatcher]:
    dispatchers = session.exec(select(Dispatcher).offset(offset).limit(limit)).all()
    return dispatchers

@app.get("/dispatchers/{dispatcher_id}")
def read_dispatcher(dispatcher_id: int, session: SessionDep) -> Dispatcher:
    dispatcher = session.get(Dispatcher, dispatcher_id)
    if not dispatcher:
        raise HTTPException(status_code=404, detail="Dispatcher not found")
    return dispatcher

@app.post("/trucks/")
def create_truck(truck: Truck, session: SessionDep) -> Truck:
    session.add(truck)
    session.commit()
    session.refresh(truck)
    return truck

@app.get("/trucks/")
def read_trucks(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Truck]:
    trucks = session.exec(select(Truck).offset(offset).limit(limit)).all()
    return trucks

@app.get("/trucks/{truck_id}")
def read_truck(truck_id: int, session: SessionDep) -> Truck:
    truck = session.get(Truck, truck_id)
    if not truck:
        raise HTTPException(status_code=404, detail="Truck not found")
    return truck

@app.post("/locations/")
def create_location(location: Location, session: SessionDep) -> Location:
    session.add(location)
    session.commit()
    session.refresh(location)
    return location

@app.get("/locations/")
def read_locations(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Location]:
    locations = session.exec(select(Location).offset(offset).limit(limit)).all()
    return locations

@app.get("/locations/{location_id}")
def read_location(location_id: int, session: SessionDep) -> Location:
    location = session.get(Location, location_id)
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    return location

@app.post("/deliveries/")
def create_delivery(delivery: Delivery, session: SessionDep) -> Delivery:
    # Each foreign key may be left blank (None), but if an id is given it must exist.
    references = [
        (delivery.driver_id, Driver, "Driver"),
        (delivery.dispatcher_id, Dispatcher, "Dispatcher"),
        (delivery.truck_id, Truck, "Truck"),
        (delivery.source_location_id, Location, "Source location"),
        (delivery.destination_location_id, Location, "Destination location"),
    ]
    for ref_id, model, label in references:
        if ref_id is not None and session.get(model, ref_id) is None:
            raise HTTPException(status_code=422, detail=f"{label} {ref_id} not found")
    session.add(delivery)
    session.commit()
    session.refresh(delivery)
    return delivery

@app.get("/deliveries/")
def read_deliveries(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Delivery]:
    deliveries = session.exec(select(Delivery).offset(offset).limit(limit)).all()
    return deliveries

@app.get("/deliveries/{delivery_id}")
def read_delivery(delivery_id: int, session: SessionDep) -> Delivery:
    delivery = session.get(Delivery, delivery_id)
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    return delivery
