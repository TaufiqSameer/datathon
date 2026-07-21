from sqlalchemy import Column, Integer, String

from app.db.database import Base


class CaseCategory(Base):
    __tablename__ = "case_category"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)