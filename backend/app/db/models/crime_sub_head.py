from sqlalchemy import Column, Integer, String

from app.db.database import Base


class CrimeSubHead(Base):
    __tablename__ = "crime_sub_head"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)