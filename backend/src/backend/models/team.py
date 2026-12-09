from datetime import datetime
from typing import Optional, Annotated
from beanie import Document, Indexed, PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field


class TeamCreate(BaseModel):
    name: str
    description: Optional[str] = None
    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    manager_id: Optional[PydanticObjectId] = None
    parent_id: Optional[PydanticObjectId] = None
    active: bool = True


class TeamUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    manager_id: Optional[PydanticObjectId] = None
    parent_id: Optional[PydanticObjectId] = None
    active: Optional[bool] = None


class TeamOut(BaseModel):
    id: PydanticObjectId = Field(alias="_id")
    name: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    updated_by: Optional[str] = None
    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None
    manager_id: Optional[PydanticObjectId] = None
    parent_id: Optional[PydanticObjectId] = None
    active: bool

    model_config = ConfigDict(populate_by_name=True)


class Team(Document):
    name: str
    description: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Annotated[datetime, Indexed()] = Field(default_factory=datetime.now)
    updated_by: Optional[str] = None

    startDate: Optional[datetime] = None
    endDate: Optional[datetime] = None

    manager_id: Optional[PydanticObjectId] = None
    parent_id: Optional[PydanticObjectId] = None

    active: bool = True

    class Settings:
        name = "teams"
