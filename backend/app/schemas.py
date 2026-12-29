from pydantic import BaseModel, ConfigDict, Field


class ListingCreate(BaseModel):
    area: str = Field(min_length=2, max_length=60)
    landmark: str = Field(max_length=120)
    bedrooms: int = Field(ge=0, le=10)
    rent_per_year: int = Field(gt=0, le=1_000_000_000)
    other_fees: int = Field(default=0, ge=0, le=1_000_000_000)
    description: str = Field(max_length=2000)
    landlord_name: str = Field(min_length=2, max_length=80)


class ListingOut(ListingCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str
