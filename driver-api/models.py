from sqlmodel import Field, SQLModel

class Driver(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    license_number: str
    status: str = 'available'

class Dispatcher(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str

class Truck(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    truck_no: int

class Location(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    address: str

class Delivery(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    driver_id: int | None = Field(default=None, foreign_key='driver.id')
    dispatcher_id: int | None = Field(default=None, foreign_key='dispatcher.id')
    truck_id: int | None = Field(default=None, foreign_key='truck.id')
    source_location_id: int | None = Field(default=None, foreign_key='location.id')
    destination_location_id: int | None = Field(default=None, foreign_key='location.id')