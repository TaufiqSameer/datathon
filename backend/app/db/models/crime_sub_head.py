from sqlalchemy import Column, Integer, String, ForeignKey


from app.db.database import Base


class CrimeSubHead(Base):
    __tablename__ = "crime_sub_head"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)
    crime_head_id = Column(
    Integer,
    ForeignKey("crime_head.id"),
    nullable=False
)