from datetime import datetime
from beanie import PydanticObjectId
from fastapi import APIRouter, HTTPException, Depends, status
from pymongo.errors import DuplicateKeyError

from backend.models.member import Member, MemberCreate, MemberUpdate, MemberOut
from backend.models.organization import Organization
from backend.models.team import Team
from backend.models.user import User
from backend.auth.current_user import get_current_member

router = APIRouter(prefix="/members", tags=["Members"])

@router.post("/", response_model=MemberOut, status_code=status.HTTP_201_CREATED)
async def create_member(
    data: MemberCreate,
    current_member: Member = Depends(get_current_member),
):
    user = await User.get(data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    org = await Organization.get(data.organization_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    team = await Team.get(data.team_id) if data.team_id else None
    if data.team_id and not team:
        raise HTTPException(status_code=404, detail="Team not found")

    manager = await Member.get(data.manager_id) if data.manager_id else None
    if data.manager_id and not manager:
        raise HTTPException(status_code=404, detail="Manager not found")

    member_dict = data.model_dump(
        exclude={"user_id", "organization_id", "team_id", "manager_id"}
    )
    member = Member(
        **member_dict,
        user=user,
        organization=org,
        team=team,
        manager=manager,
        updated_by=f"{current_member.firstName} {current_member.lastName}",
    )

    try:
        await member.insert()
    except DuplicateKeyError:
        raise HTTPException(
            status_code=400,
            detail="Member with this email or user/organization combination already exists",
        )

    return await Member.get(member.id, fetch_links=True)


@router.get("/org/{org_id}", response_model=list[MemberOut])
async def get_members_by_org(
    org_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    return (
        await Member.find(Member.organization.id == org_id, fetch_links=True)
        .sort(+Member.lastName, +Member.firstName)
        .to_list()
    )

@router.get("/team/{team_id}", response_model=list[MemberOut])
async def get_members_by_team(
    team_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    return (
        await Member.find(Member.team.id == team_id, fetch_links=True)
        .sort(+Member.lastName, +Member.firstName)
        .to_list()
    )

@router.get("/{member_id}", response_model=MemberOut)
async def get_member(
    member_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    member = await Member.get(member_id, fetch_links=True)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member

@router.patch("/{member_id}", response_model=MemberOut)
async def update_member(
    member_id: PydanticObjectId,
    data: MemberUpdate,
    current_member: Member = Depends(get_current_member),
):
    member = await Member.get(member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    update_data = data.model_dump(exclude_unset=True)

    if "team_id" in update_data:
        team_id = update_data.pop("team_id")
        member.team = await Team.get(team_id) if team_id else None

    if "manager_id" in update_data:
        manager_id = update_data.pop("manager_id")
        if manager_id == member_id:
            raise HTTPException(status_code=400, detail="Member cannot be their own manager")
        member.manager = await Member.get(manager_id) if manager_id else None

    for key, value in update_data.items():
        setattr(member, key, value)

    member.updated_at = datetime.now()
    member.updated_by = f"{current_member.firstName} {current_member.lastName}"

    try:
        await member.save()
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="Email already in use")

    return await Member.get(member.id, fetch_links=True)

@router.delete("/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_member(
    member_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    member = await Member.get(member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    await member.delete()
