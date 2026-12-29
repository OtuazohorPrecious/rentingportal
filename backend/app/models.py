from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Listing(Base):
    __tablename__ = "listings"

    id: Mapped[int] = mapped_column(primary_key=True)
    area: Mapped[str] = mapped_column(index=True)
    landmark: Mapped[str]
    bedrooms: Mapped[int]
    rent_per_year: Mapped[int]
    other_fees: Mapped[int] = mapped_column(default=0)
    description: Mapped[str]
    landlord_name: Mapped[str]
    status: Mapped[str] = mapped_column(default="pending")