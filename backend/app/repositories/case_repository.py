from sqlalchemy.orm import Session

from app.db.models.case_master import CaseMaster
from app.schemas.case_create import CaseCreate


class CaseRepository:

    @staticmethod
    def create(db: Session, case: CaseCreate) -> CaseMaster:
        db_case = CaseMaster(**case.model_dump())

        db.add(db_case)

        db.commit()

        db.refresh(db_case)

        return db_case