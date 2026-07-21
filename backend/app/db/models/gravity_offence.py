from sqlalchemy import Column, Integer, String

from app.db.database import Base


class GravityOffence(Base):
    __tablename__ = "gravity_offence"

    id = Column(Integer, primary_key=True)

    level = Column(String(50), nullable=False)