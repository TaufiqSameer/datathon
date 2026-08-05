from sqlalchemy.orm import Session

from app.repositories.case_repository import CaseRepository
from app.schemas.case_create import CaseCreate,CaseUpdate,CaseListResponse
from typing import List,Optional;
from fastapi import HTTPException,status
class CaseService:

    @staticmethod
    def create_case(
        db: Session,
        case: CaseCreate,
    ):
        return CaseRepository.create(db, case)
    @staticmethod
    def get_all_cases(
        db: Session,
        fir_number: Optional[str] = None,
        police_station_id: Optional[int] = None,
        case_status_id: Optional[int] = None,
        page: int = 1,
        limit: int = 10,
    ):
        total, items = CaseRepository.get_all(
            db,
            fir_number,
            police_station_id,
            case_status_id,
            page,
            limit,
        )

        return CaseListResponse(
            total=total,
            page=page,
            limit=limit,
            items=items,
        )
    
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
        