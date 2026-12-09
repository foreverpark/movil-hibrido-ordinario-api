from beanie import PydanticObjectId
from fastapi import APIRouter, HTTPException, Depends, status

from backend.models.organization import Organization, OrganizationCreate, OrganizationUpdate, OrganizationOut

from backend.models.user import User
from backend.models.member import Member
from backend.auth.current_user import get_current_member

router = APIRouter(prefix="/organizations", tags=["Organizations"])

@router.post("/", response_model=OrganizationOut, status_code=status.HTTP_201_CREATED)
async def create_organization(
    data: OrganizationCreate,
    current_member: Member = Depends(get_current_member),
):
    admins = []
    if data.admin_ids:
        admins = await User.find({"_id": {"$in": data.admin_ids}}).to_list()

    org = Organization(
        name=data.name,
        admins=admins,
        active=data.active,
    )
    await org.insert()
    return await Organization.get(org.id, fetch_links=True)

@router.get("/", response_model=list[OrganizationOut])
async def get_organizations(current_member: Member = Depends(get_current_member)):
    return await Organization.find_all(fetch_links=True).to_list()

@router.get("/{org_id}", response_model=OrganizationOut)
async def get_organization(
    org_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    org = await Organization.get(org_id, fetch_links=True)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org

@router.patch("/{org_id}", response_model=OrganizationOut)
async def update_organization(
    org_id: PydanticObjectId,
    data: OrganizationUpdate,
    current_member: Member = Depends(get_current_member),
):
    org = await Organization.get(org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    update_data = data.model_dump(exclude_unset=True)

    if "admin_ids" in update_data:
        admin_ids = update_data.pop("admin_ids")
        org.admins = await User.find({"_id": {"$in": admin_ids}}).to_list()

    for key, value in update_data.items():
        setattr(org, key, value)

    await org.save()
    return await Organization.get(org.id, fetch_links=True)

@router.delete("/{org_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_organization(
    org_id: PydanticObjectId,
    current_member: Member = Depends(get_current_member),
):
    org = await Organization.get(org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    await org.delete()
