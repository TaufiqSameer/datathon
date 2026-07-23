from sqlalchemy.orm import Session

from app.repositories.case_repository import CaseRepository
from app.schemas.case_create import CaseCreate


class CaseService:

    @staticmethod
    def create_case(
        db: Session,
        case: CaseCreate,
    ):
        return CaseRepository.create(db, case)