
"""
SmartDMTT - API for managing Regions and Districts.

Provides CRUD operations for regions and districts, essential for Super Admins
to configure the system's territorial hierarchy.
"""
from typing import List
from fastapi import APIRouter, HTTPException, status

from app.models.region import Region
from app.models.district import District
from app.schemas.region import Region_Pydantic, RegionIn_Pydantic, District_Pydantic, DistrictIn_Pydantic

router = APIRouter(tags=["Territorial Hierarchy"], prefix="/regions")

# --- Region Endpoints ---

@router.post("/", response_model=Region_Pydantic, status_code=status.HTTP_201_CREATED)
async def create_region(region_in: RegionIn_Pydantic):
    """Create a new region."""
    region = await Region.create(**region_in.dict())
    return await Region_Pydantic.from_tortoise_orm(region)

@router.get("/", response_model=List[Region_Pydantic])
async def get_all_regions():
    """Get a list of all regions."""
    return await Region_Pydantic.from_queryset(Region.all())

@router.get("/{region_id}", response_model=Region_Pydantic)
async def get_region(region_id: int):
    """Get a specific region by its ID."""
    region = await Region.get_or_none(id=region_id)
    if not region:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Region not found")
    return await Region_Pydantic.from_tortoise_orm(region)

# --- District Endpoints ---

@router.post("/districts", response_model=District_Pydantic, status_code=status.HTTP_201_CREATED)
async def create_district(district_in: DistrictIn_Pydantic):
    """Create a new district within a region."""
    # Verify that the region exists
    if not await Region.exists(id=district_in.region_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Region not found")
    district = await District.create(**district_in.dict())
    return await District_Pydantic.from_tortoise_orm(district)

@router.get("/districts", response_model=List[District_Pydantic])
async def get_all_districts(region_id: int = None):
    """Get all districts, optionally filtered by region_id."""
    query = District.all()
    if region_id:
        query = query.filter(region_id=region_id)
    return await District_Pydantic.from_queryset(query)

@router.get("/districts/{district_id}", response_model=District_Pydantic)
async def get_district(district_id: int):
    """Get a specific district by its ID."""
    district = await District.get_or_none(id=district_id).prefetch_related("region")
    if not district:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="District not found")
    return await District_Pydantic.from_tortoise_orm(district)
