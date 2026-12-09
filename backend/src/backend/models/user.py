from datetime import datetime
from typing import Annotated, Any, Optional

from beanie import Document, Indexed, PydanticObjectId
from pydantic import BaseModel, EmailStr

class UserMembershipInfo(BaseModel):
    organization_id: PydanticObjectId
    organization_name: str
    member_id: PydanticObjectId
    active: bool

class UserContextOut(BaseModel):
    user_id: PydanticObjectId
    email: EmailStr
    memberships: list[UserMembershipInfo] = []

class UserAuth(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    first_name: str | None = None
    last_name: str | None = None


class UserOut(BaseModel):
    email: EmailStr
    first_name: str | None = None
    last_name: str | None = None
    disabled: bool = False

class UserExternalOut(BaseModel):
    user_id: PydanticObjectId
    email: EmailStr
    disabled: bool = False

class User(Document):
    email: Annotated[EmailStr, Indexed(unique=True)]
    first_name: str | None = None
    last_name: str | None = None
    disabled: bool = False
    password: str
    email_confirmed_at: datetime | None = None

    def __repr__(self) -> str:
        return f"<User {self.email}>"

    def __str__(self) -> str:
        return self.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, User):
            return self.email == other.email
        return False

    @property
    def created(self) -> datetime | None:
        return self.id.generation_time if self.id else None

    @property
    def jwt_subject(self) -> dict[str, Any]:
        return {"username": self.email}

    @classmethod
    async def by_email(cls, email: str) -> Optional["User"]:
        return await cls.find_one(cls.email == email)

    def update_email(self, new_email: str) -> None:
        """Update email logging and replace."""
        self.email = new_email
