from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from typing import TypedDict


class Rank(Enum):
    CADET = "cadet",
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMANDER = "comander"


class MemberType(TypedDict):
    member_id: str
    name: str
    rank: Rank
    age: int
    specialization: str
    years_experience: int
    is_active: bool


class SpaceMissionType(TypedDict):
    mission_id: str
    mission_name: str
    destination: str
    launch_date: datetime
    duration_days: int
    crew: list[MemberType]
    mission_status: str
    budget_millions: float


SPACE_MISSIONS: list[SpaceMissionType] = [
    {
        'mission_id': 'M2024_TITAN',
        'mission_name': 'Solar Observatory Research Mission',
        'destination': 'Solar Observatory',
        'launch_date':
        datetime.fromisoformat('2023-07-10T00:00:00'),
        'duration_days': 451,
        'crew': [
            {
                'member_id': 'CM001',
                'name': 'Sarah Williams',
                'rank': Rank.CAPTAIN,
                'age': 43,
                'specialization': 'Mission Command',
                'years_experience': 19,
                'is_active': True
            },
            {
                'member_id': 'CM002',
                'name': 'James Hernandez',
                'rank': Rank.CADET,
                'age': 43,
                'specialization': 'Pilot',
                'years_experience': 30,
                'is_active': True
            },
            {
                'member_id': 'CM003',
                'name': 'Anna Jones',
                'rank': Rank.CADET,
                'age': 35,
                'specialization': 'Communications',
                'years_experience': 15,
                'is_active': True
            },
            {
                'member_id': 'CM004',
                'name': 'David Smith',
                'rank': Rank.CADET,
                'age': 27,
                'specialization': 'Security',
                'years_experience': 15,
                'is_active': True
            },
            {
                'member_id': 'CM005',
                'name': 'Maria Jones',
                'rank': Rank.CADET,
                'age': 55,
                'specialization': 'Research',
                'years_experience': 30,
                'is_active': True
            }
        ],
        'mission_status': 'planned',
        'budget_millions': 2208.1
    },
    {
        'mission_id': 'M2024_MARS',
        'mission_name': 'Jupiter Orbit Colony Mission',
        'destination': 'Jupiter Orbit',
        'launch_date':
        datetime.fromisoformat('2023-07-10T00:00:00'),
        'duration_days': 1065,
        'crew': [
            {
                'member_id': 'CM011',
                'name': 'Emma Brown',
                'rank': Rank.OFFICER,
                'age': 49,
                'specialization': 'Mission Command',
                'years_experience': 27,
                'is_active': True
            },
            {
                'member_id': 'CM012',
                'name': 'John Hernandez',
                'rank': Rank.OFFICER,
                'age': 36,
                'specialization': 'Science Officer',
                'years_experience': 22,
                'is_active': True
            },
            {
                'member_id': 'CM013',
                'name': 'Sofia Rodriguez',
                'rank': Rank.CADET,
                'age': 29,
                'specialization': 'Life Support',
                'years_experience': 20,
                'is_active': True
            },
            {
                'member_id': 'CM014',
                'name': 'Sofia Lopez',
                'rank': Rank.CADET,
                'age': 44,
                'specialization': 'Systems Analysis',
                'years_experience': 25,
                'is_active': True
            }
        ],
        'mission_status': 'planned',
        'budget_millions': 4626.0
    }
]


class Member(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime | str
    duration_days: int = Field(ge=1, le=3650)
    crew: list[Member]
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1, le=10000000000)

    @model_validator(mode='after')
    def after_validation(self):
        if self.mission_id[0] != 'M':
            raise ValueError('Mission ID must start with "M"')
        crew_member = [cr.rank for cr in self.crew]
        if (
            Rank.COMANDER not in crew_member
                and Rank.CAPTAIN not in crew_member):
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            counter = 0
            for member in self.crew:
                if member.years_experience > 5:
                    counter += 1
            if counter < (len(self.crew) / 2):
                raise ValueError(
                    "Long missions (> 365 days) need 50%"
                    "experienced crew (5+ years)"
                    )
        for member in self.crew:
            if member.is_active is False:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    valid_data = SPACE_MISSIONS[0]
    invalid_data = SPACE_MISSIONS[1]

    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        print("Valid mission created:")
        mission = SpaceMission.model_validate(valid_data)
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days}")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for member in mission.crew:
            print(f"- {member.name} ({member.rank}) - {member.specialization}")
    except ValidationError as e:
        for err in e.errors():
            msg = err["msg"].removeprefix('Value error, ')
            print(msg)

    print("=========================================")
    print("Expected validation error:")
    try:
        SpaceMission.model_validate(invalid_data)
    except ValidationError as e:
        for err in e.errors():
            msg = err["msg"].removeprefix('Value error, ')
            print(msg)


if __name__ == "__main__":
    main()
