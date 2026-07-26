from sqlalchemy.orm import Session

from app.repositories.case_repository import CaseRepository
from app.schemas.case_create import CaseCreate,CaseUpdate
from typing import List;
from fastapi import HTTPException,status
class CaseService:

    @staticmethod
    def create_case(
        db: Session,
        case: CaseCreate,
    ):
        return CaseRepository.create(db, case)
    @staticmethod
    def get_all_cases(db: Session) -> List:
        return CaseRepository.get_all(db)
    
    @staticmethod
    def get_case(db : Session,case_id : int):
        case = CaseRepository.get_by_id(db,case_id)
         
        if case == None:
             raise HTTPException(
                 status_code=status.HTTP_404_NOT_FOUND,
                 detail="Given Id is not found"
             )
        return case
    
    @staticmethod
    def update_case(db : Session,case_id : int,updated_case : CaseUpdate):
        case = CaseRepository.update(db ,case_id,updated_case);
        
        if case is None :
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Case not found"
            )
            
        return case
    @staticmethod
    def delete_case(db : Session, case_id : int):
        deleted = CaseRepository.delete(db,case_id=case_id);
        if not deleted :
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="case id not found"
            )
        