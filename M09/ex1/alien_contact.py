from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from typing import TypedDict, Optional


def main() -> None:
    print("Alien Contact Log Validation")

    class ContactType(Enum):
        RADIO = 'radio'
        VISUAL = 'visual'
        PHYSICAL = 'physical'
        TELEPATHIC = 'telepathic'

    class ContactDataType(TypedDict):
        contact_id: str
        timestamp: str
        location: str
        contact_type: ContactType
        signal_strength: float
        duration_minutes: int
        witness_count: int
        message_received: Optional[str]
        is_verified: bool

    data_raw: list[ContactDataType] = [
        {
            'contact_id': 'AC_2024_012',
            'timestamp': '2024-07-04T00:00:00',
            'location': 'International Space Station',
            'contact_type': ContactType.RADIO,
            'signal_strength': 5.3,
            'duration_minutes': 111,
            'witness_count': 2,
            'message_received': 'Greetings from Zeta Reticuli',
            'is_verified': True
        },
        {
            'contact_id': 'AC_2024_013',
            'timestamp': '2024-02-12T00:00:00',
            'location': 'Antarctic Research Station',
            'contact_type': ContactType.TELEPATHIC,
            'signal_strength': 6.8,
            'duration_minutes': 228,
            'witness_count': 2,
            'message_received': None,
            'is_verified': True
        }
    ]

    class DataValidation(BaseModel):
        contact_id: str = Field(min_length=5, max_length=15)
        timestamp: datetime | str
        location: str = Field(min_length=3, max_length=100)
        contact_type: ContactType = Field(description="class from Enum")
        signal_strength: float = Field(ge=0, le=10)
        duration_minutes: int = Field(ge=1, le=1440)
        witness_count: int = Field(ge=1, le=100)
        message_received: Optional[str] = Field(max_length=500, default=None)
        is_verified: bool = Field(default=False)

        @model_validator(mode='after')
        def after_validate(self):
            if self.contact_id[0] != 'A' or self.contact_id[1] != 'C':
                raise ValueError("contact_id must start with 'AC'")
            if self.is_verified is False:
                raise ValueError("Alien contact not verified")
            if (self.contact_type.value == 'telepathic'
                    and self.witness_count < 3):
                m = "Telepathic contact requires at least 3 witnesses"
                raise ValueError(m)
            if self.signal_strength > 7 and not self.message_received:
                m = "Strong signals (> 7.0) should include received messages"
                raise ValueError(m)
            return self

    con = data_raw[0]

    print("======================================")
    print("Valid contact report:")
    try:
        contact = DataValidation(**con)
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        if contact.message_received:
            print(f"Message: {contact.message_received}")

    except ValidationError as e:
        for err in e.errors():
            print(err["msg"])

    print("======================================")
    n_contact = data_raw[1]
    try:
        print("Expected validation error:")
        contact = DataValidation(**n_contact)
    except ValidationError as e:
        for err in e.errors():
            msg = err["msg"].removeprefix('Value error, ')
            print(msg)


if __name__ == "__main__":
    main()
