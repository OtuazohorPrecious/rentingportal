from sqlalchemy import select

from app.database import SessionLocal
from app.models import Listing

HOMES = [
    (
        "Yaba",
        "near the main market",
        1,
        1_800_000,
        290_000,
        "Bright mini flat with tiled floors.",
        "Mrs. Bola",
    ),
    (
        "Yaba",
        "near the university side",
        2,
        1_950_000,
        300_000,
        "Two bedrooms, prepaid meter.",
        "Mr. Tunde",
    ),
    (
        "Surulere",
        "near the stadium side",
        2,
        2_600_000,
        400_000,
        "Wide parlour and a back balcony.",
        "Mr. Femi",
    ),
    (
        "Gbagada",
        "inside an estate",
        3,
        4_200_000,
        730_000,
        "Family flat with two parking spaces.",
        "Mrs. Bola",
    ),
    (
        "Lekki Phase 1",
        "close to the first gate",
        1,
        5_000_000,
        1_500_000,
        "Serviced one-bedroom.",
        "Mrs. Ngozi",
    ),
]

with SessionLocal() as db:
    if db.scalars(select(Listing)).first():
        print("Listings already exist, nothing added.")
    else:
        for area, landmark, bedrooms, rent, fees, description, landlord in HOMES:
            db.add(
                Listing(
                    area=area,
                    landmark=landmark,
                    bedrooms=bedrooms,
                    rent_per_year=rent,
                    other_fees=fees,
                    description=description,
                    landlord_name=landlord,
                    status="live",
                )
            )
        db.commit()
        print(f"Added {len(HOMES)} made-up listings.")
