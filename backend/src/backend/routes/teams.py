from datetime import datetime
from beanie import PydanticObjectId
from fastapi import APIRouter, HTTPException, Depends, status

from backend.models.team import Team, TeamCreate, TeamUpdate, TeamOut
from backend.models.member import Member
from backend.auth.current_user import get_current_member

router = APIRouter(prefix="/teams", tags=["Teams"])

@router.post("/", response_model=TeamOut, status_code=status.HTTP_201_CREATED)
async def create_team(
    data: TeamCreate,
    current_member: Member = Depends(get_current_member),
):
    team = Team(
        **data.model_dump(),
        updated_by=f"{current_member.firstName} {current_member.lastName}",
    )
    await team.insert()
    return team

@router.get("/", response_model=list[TeamOut])
async def get_teams(current_member: Member = Depends(get_current_member)):
    return await Team.find_all().sort(+Team.name).to_list()

@router.get("/{team_id}", response_model=TeamOut)
async def get_team(
    team_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    team = await Team.get(team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

@router.patch("/{team_id}", response_model=TeamOut)
async def update_team(
    team_id: PydanticObjectId,
    data: TeamUpdate,
    current_member: Member = Depends(get_current_member),
):
    team = await Team.get(team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(team, key, value)

    team.updated_at = datetime.now()
    team.updated_by = f"{current_member.firstName} {current_member.lastName}"
    await team.save()
    return team

@router.delete("/{team_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_team(
    team_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    team = await Team.get(team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    await team.delete()
