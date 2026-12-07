from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import TypedDict,  Optional


class Station(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime | str
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(max_length=200, default=None)


class StationDataType(TypedDict):
    station_id: str
    name: str
    crew_size: int
    power_level: float
    oxygen_level: float
    last_maintenance: datetime
    is_operational: bool
    notes: Optional[str]


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    data: list[StationDataType] = [
            {
                'station_id': 'ABR266',
                'name': 'Asteroid Belt Relay',
                'crew_size': 1,
                'power_level': 76.0,
                'oxygen_level': 88.8,
                'last_maintenance':
                datetime.fromisoformat('2023-07-10T00:00:00'),
                'is_operational': True,
                'notes': 'System diagnostics required'
            },
            {
                'station_id': 'LGW723',
                'name': 'Mars Orbital Platform',
                'crew_size': 110,
                'power_level': 90.8,
                'oxygen_level': 87.3,
                'last_maintenance':
                datetime.fromisoformat('2023-07-10T00:00:00'),
                'is_operational': False,
                'notes': 'System diagnostics required'
            }
        ]

    try:
        station = Station(**data[0])
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        status = "Operational" if station.is_operational else "Broken"
        print(f"Status: {status}")
        print(f"Notes: {station.notes}")
    except ValidationError as e:
        for err in e.errors():
            print(err["msg"])
    print("========================================")

    try:
        station = Station(**data[1])
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        status = "Operational" if station.is_operational else "Broken"
        print(f"Status: {status}")
        print(f"Notes: {station.notes}")
    except ValidationError as e:
        print("Expected validation error:")
        for err in e.errors():
            print(err["msg"])


if __name__ == "__main__":

    main()
