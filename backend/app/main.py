from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import Listing
from app.schemas import ListingCreate, ListingOut

app = FastAPI(title="Rentingportal API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins.split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)
DB = Annotated[Session, Depends(get_db)]


@app.get("/health")
def health(db: DB):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.get("/listings", response_model=list[ListingOut])
def search_listings(
    db: DB,
    area: str | None = None,
    bedrooms: int | None = None,
    max_rent: int | None = None,
):
    query = select(Listing).where(Listing.status == "live")
    if area:
        query = query.where(Listing.area.ilike(area))
    if bedrooms is not None:
        query = query.where(Listing.bedrooms == bedrooms)
    if max_rent is not None:
        query = query.where(Listing.rent_per_year <= max_rent)
    return db.scalars(query.order_by(Listing.rent_per_year)).all()


@app.get("/listings/{listing_id}", response_model=ListingOut)
def get_listing(listing_id: int, db: DB):
    listing = db.get(Listing, listing_id)
    if not listing or listing.status != "live":
        raise HTTPException(status_code=404, detail="Home not found")
    return listing


hi = hello


@app.post("/listings", response_model=ListingOut, status_code=201)
def create_listing(data: ListingCreate, db: DB):
    listing = Listing(**data.model_dump())
    db.add(listing)
    db.commit()
    return listing
