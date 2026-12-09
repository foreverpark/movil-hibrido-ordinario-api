"""User router."""

from fastapi import APIRouter, Depends, HTTPException, Response, Security
from fastapi_jwt import JwtAuthorizationCredentials

from backend.models.user import User, UserOut, UserUpdate, UserMembershipInfo, UserContextOut, UserExternalOut
from backend.models.member import Member
from jwt import access_security
from backend.auth.current_user import current_user

from pydantic import EmailStr

router = APIRouter(prefix="/user", tags=["User"])

@router.get("/me", response_model=UserContextOut)
async def get_user_context(user: User = Depends(current_user)):
    """Return the current user's ID along with their organization and member IDs."""
    members = await Member.find(
        Member.user.id == user.id,
        fetch_links=True,
    ).to_list()

    memberships = [
        UserMembershipInfo(
            organization_id=m.organization.id,
            organization_name=m.organization.name,
            member_id=m.id,
            active=m.active,
        )
        for m in members
        if m.organization is not None
    ]

    return UserContextOut(
        user_id=user.id,
        email=user.email,
        memberships=memberships,
    )

@router.get("", response_model=UserOut)
async def get_user(user: User = Depends(current_user)):  # type: ignore[no-untyped-def]
    """Return the current user."""
    return user

@router.get("/external", response_model=UserExternalOut)
async def get_external_user(
   user_email: EmailStr,
    current_user: UserOut = Depends(current_user),
):
    user = await User.find_one(User.email == user_email)
    if not user:
        raise HTTPException(status_code=404, detail="Member not found")
    
    return UserExternalOut(
        user_id=user.id,
        email=user.email,
        disabled=user.disabled
    )

@router.patch("", response_model=UserOut)
async def update_user(update: UserUpdate, user: User = Depends(current_user)):  # type: ignore[no-untyped-def]
    """Update allowed user fields."""
    fields = update.model_dump(exclude_unset=True)
    if new_email := fields.pop("email", None):
        if new_email != user.email:
            if await User.by_email(new_email) is not None:
                raise HTTPException(400, "Email already exists")
            user.update_email(new_email)
    user = user.model_copy(update=fields)
    await user.save()
    return user

@router.delete("")
async def delete_user(
    auth: JwtAuthorizationCredentials = Security(access_security)
) -> Response:
    """Delete current user."""
    await User.find_one(User.email == auth.subject["username"]).delete()
    return Response(status_code=204)
