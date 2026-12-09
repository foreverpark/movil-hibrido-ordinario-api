from datetime import datetime
from typing import Annotated, Optional
from beanie import Document, Indexed, Link, PydanticObjectId
from pydantic import EmailStr, Field, model_validator
from pymongo import IndexModel, ASCENDING

from .organization import Organization
from .team import Team, TeamOut
from .user import User

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from .user import UserOut

class ContactMethod(BaseModel):
    platform: str
    tag: str

class MemberCreate(BaseModel):
    user_id: PydanticObjectId
    organization_id: PydanticObjectId
    firstName: str
    middleName: Optional[str] = None
    lastName: str
    preferredFirstName: Optional[str] = None
    preferredLastName: Optional[str] = None
    title: str = "No title"
    mainEmail: EmailStr
    secondaryEmail: Optional[EmailStr] = None
    commencementDate: datetime
    endDate: Optional[datetime] = None
    contractStartDate: Optional[datetime] = None
    contractEndDate: Optional[datetime] = None
    payRate: Optional[float] = None
    payFrequency: Optional[str] = None
    employmentType: Optional[str] = None
    arrangementType: Optional[str] = None
    team_id: Optional[PydanticObjectId] = None
    manager_id: Optional[PydanticObjectId] = None
    contactMethods: list[ContactMethod] = []
    active: bool = True

class MemberUpdate(BaseModel):
    firstName: Optional[str] = None
    middleName: Optional[str] = None
    lastName: Optional[str] = None
    preferredFirstName: Optional[str] = None
    preferredLastName: Optional[str] = None
    title: Optional[str] = None
    mainEmail: Optional[EmailStr] = None
    secondaryEmail: Optional[EmailStr] = None
    commencementDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    contractStartDate: Optional[datetime] = None
    contractEndDate: Optional[datetime] = None
    payRate: Optional[float] = None
    payFrequency: Optional[str] = None
    employmentType: Optional[str] = None
    arrangementType: Optional[str] = None
    team_id: Optional[PydanticObjectId] = None
    manager_id: Optional[PydanticObjectId] = None
    contactMethods: Optional[list[ContactMethod]] = None
    active: Optional[bool] = None

class ManagerOut(BaseModel):
  id: PydanticObjectId = Field(alias="_id")
  
  firstName: str
  middleName: Optional[str] = None
  lastName: str
  preferredFirstName: Optional[str] = None
  preferredLastName: Optional[str] = None
  title: str

  mainEmail: EmailStr

  active: bool

  model_config = ConfigDict(populate_by_name=True)

class MemberOut(BaseModel):
    id: PydanticObjectId = Field(alias="_id")
    user: UserOut
    
    firstName: str
    middleName: Optional[str] = None
    lastName: str
    preferredFirstName: Optional[str] = None
    preferredLastName: Optional[str] = None
    title: str

    mainEmail: EmailStr
    secondaryEmail: Optional[EmailStr] = None

    commencementDate: datetime
    endDate: Optional[datetime] = None
    contractStartDate: Optional[datetime] = None
    contractEndDate: Optional[datetime] = None
    payRate: Optional[float] = None
    payFrequency: Optional[str] = None
    employmentType: Optional[str] = None
    arrangementType: Optional[str] = None

    team: Optional[TeamOut] = None
    manager: Optional[MemberOut] = None
    contactMethods: list[ContactMethod] = []
    updated_by: Optional[str] = None
    active: bool

    model_config = ConfigDict(populate_by_name=True)

class Member(Document):
    user: Link[User]
    organization: Link[Organization]

    firstName: str
    middleName: Optional[str] = None
    lastName: str
    preferredFirstName: Optional[str] = None
    preferredLastName: Optional[str] = None

    title: str = "No title"

    mainEmail: Annotated[EmailStr, Indexed(unique=True)]
    secondaryEmail: Optional[Annotated[EmailStr, Indexed(unique=True, sparse=True)]] = None

    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    updated_by: Optional[str] = None

    commencementDate: datetime
    endDate: Optional[datetime] = None

    contractStartDate: Optional[datetime] = None
    contractEndDate: Optional[datetime] = None
    payRate: Optional[float] = None
    payFrequency: Optional[str] = None
    employmentType: Optional[str] = None
    arrangementType: Optional[str] = None

    team: Optional[Link[Team]] = None
    manager: Optional[Link["Member"]] = None
    contactMethods: list[ContactMethod] = []

    active: bool = True

    @model_validator(mode="after")
    def set_preferred_names(self) -> "Member":
        if self.preferredFirstName is None:
            self.preferredFirstName = self.firstName
        if self.preferredLastName is None:
            self.preferredLastName = self.lastName
        return self

    class Settings:
      name = "members"
      indexes = [IndexModel(
         [
            ("organization.$id", ASCENDING),
            ("user.$id", ASCENDING)
            ],
            unique=True,)]
