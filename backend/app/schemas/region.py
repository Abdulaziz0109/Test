
"""
SmartDMTT - Pydantic schemas for Regions and Districts.

These schemas are used for data validation and serialization when interacting
with the API endpoints for territorial hierarchy.
"""
from tortoise.contrib.pydantic import pydantic_model_creator, pydantic_queryset_creator

from app.models.region import Region
from app.models.district import District

# --- Region Schemas ---

# Schema for representing a Region in API responses
Region_Pydantic = pydantic_model_creator(Region)

# Schema for creating a new Region (input)
RegionIn_Pydantic = pydantic_model_creator(Region, name="RegionIn", exclude_readonly=True)

# --- District Schemas ---

# Schema for representing a District, including its related Region info
District_Pydantic = pydantic_model_creator(District)

# Schema for creating a new District (input)
DistrictIn_Pydantic = pydantic_model_creator(
    District, 
    name="DistrictIn", 
    exclude_readonly=True, 
    exclude=["id"] # Exclude id as it's auto-generated
)

# Schema for representing a list of Districts
District_Pydantic_List = pydantic_queryset_creator(District)

