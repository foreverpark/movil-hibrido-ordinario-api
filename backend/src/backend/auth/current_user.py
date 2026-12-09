"""Current user dependency."""

from beanie import PydanticObjectId
from fastapi import Depends, HTTPException, Security
from backend.models.member import Member
from backend.models.organization import Organization
from backend.models.user import User
from fastapi_jwt import JwtAuthorizationCredentials
from jwt import access_security, user_from_credentials


async def current_user(
    auth: JwtAuthorizationCredentials = Security(access_security)
) -> User:
    """Return the current authorized user."""
    if not auth:
        raise HTTPException(401, "No authorization credentials found")
    user = await user_from_credentials(auth)
    if user is None:
        raise HTTPException(404, "Authorized user could not be found")
    return user

async def get_current_member(
    org_id: PydanticObjectId,
    user: User = Depends(current_user),
) -> Member:
    organization = await Organization.get(org_id)
    if not organization:
        raise HTTPException(status_code=404, detail="Organization not found")

    membership = await Member.find_one(
        Member.organization.id == org_id,
        Member.user.id == user.id,
        Member.active == True,
    )
    if not membership:
        raise HTTPException(status_code=403, detail="Not a member of this organization")

    return membership
