from sqlalchemy import Column,Integer,String,Date,ForeignKey,DECIMAL,Text,DateTime
from app.db.database import Base

class CaseMaster(Base):
    __tablename__ = "case_master";
    
    id = Column(Integer, primary_key=True);
    fir_number = Column(String(50), nullable=False);
    crime_registered_date = Column(Date)
    police_person_id = Column(Integer,ForeignKey("employee.id"),nullable=False);
    police_station_id = Column(Integer,ForeignKey("unit.id"),nullable=False);
    gravity_offence_id = Column(Integer,ForeignKey("gravity_offence.id"),nullable=False);
    crime_major_head_id = Column(Integer,ForeignKey("crime_head.id"),nullable=False)
    crime_minor_head_id = Column(Integer,ForeignKey("crime_sub_head.id"),nullable=False,)
    case_status_id = Column(Integer,ForeignKey("case_status.id"), nullable=False)
    court_id = Column(
            Integer,
            ForeignKey("court.id"),
            nullable=True,
        )
    incident_from_date = Column(DateTime)
    incident_to_date = Column(DateTime)
    info_received_ps_date = Column(DateTime)
    latitude = Column(DECIMAL(10, 7))
    longitude = Column(DECIMAL(10, 7))
    brief_facts = Column(Text)
    
    
    