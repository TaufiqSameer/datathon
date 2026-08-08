from app.db.database import SessionLocal

from app.db.models.crime_head import CrimeHead
from app.db.models.crime_sub_head import CrimeSubHead
from app.db.models.case_status import CaseStatus
from app.db.models.gravity_offence import GravityOffence
from app.db.models.case_category import CaseCategory
from app.db.models.unit import Unit
from app.db.models.employee import Employee
from app.db.models.court import Court


def seed_database():

    db = SessionLocal()

    try:

        # Prevent duplicate seeding


        # -------------------------
        # Crime hierarchy
        # -------------------------

        crime_structure = {

            "Crimes Against Property": [
                "Theft",
                "Robbery",
                "Burglary",
                "Vehicle Theft"
            ],

            "Crimes Against Body": [
                "Murder",
                "Attempt to Murder",
                "Assault"
            ],

            "Cyber Crime": [
                "Online Fraud",
                "Cyber Harassment",
                "Identity Theft"
            ],

            "Crimes Against Women": [
                "Dowry Harassment",
                "Domestic Violence",
                "Sexual Assault"
            ],

            "Economic Offences": [
                "Financial Fraud",
                "Forgery"
            ]
        }


        # -------------------------
        # Create Crime Heads
        # -------------------------

        if db.query(CrimeHead).count() == 0:

            crime_heads = []

            for head_name in crime_structure.keys():

                crime_heads.append(
                    CrimeHead(
                        name=head_name
                    )
                )

            db.add_all(crime_heads)
            db.commit()

        else:
            crime_heads = db.query(CrimeHead).all()



        # -------------------------
        # Create Crime Sub Heads
        # -------------------------

        crime_sub_heads = []


        for crime_head in crime_heads:

            sub_heads = crime_structure[
                crime_head.name
            ]

            for sub_name in sub_heads:

                crime_sub_heads.append(
                    CrimeSubHead(
                        name=sub_name,
                        crime_head_id=crime_head.id
                    )
                )


        db.add_all(crime_sub_heads)



        # -------------------------
        # Case Status
        # -------------------------

        if db.query(CaseStatus).count() == 0:

            statuses = [
                CaseStatus(status="Under Investigation"),
                CaseStatus(status="Charge Sheet Filed"),
                CaseStatus(status="Closed"),
                CaseStatus(status="Pending Trial"),
                CaseStatus(status="Acquitted"),
            ]

            db.add_all(statuses)
            db.commit()



        # -------------------------
        # Gravity Offence
        # -------------------------

        if db.query(GravityOffence).count() == 0:

            gravity_levels = [
                GravityOffence(level="Heinous"),
                GravityOffence(level="Serious"),
                GravityOffence(level="Moderate"),
                GravityOffence(level="Non-Heinous"),
            ]

            db.add_all(gravity_levels)
            db.commit()



        # -------------------------
        # Case Categories
        # -------------------------

        if db.query(CaseCategory).count() == 0:

            categories = [
                CaseCategory(name="FIR"),
                CaseCategory(name="Zero FIR"),
                CaseCategory(name="UDR"),
            ]

            db.add_all(categories)
            db.commit()


            print("Database seeded successfully!")
            
        # -------------------------
# Units / Police Stations
# -------------------------

        if db.query(Unit).count() == 0:

            units = []

            for i in range(1, 51):

                units.append(
                    Unit(
                        name=f"Police Station {i}"
                    )
                )

            db.add_all(units)
            db.commit()
            
            if db.query(Employee).count() == 0:

                employees = []

                for i in range(1, 501):

                    employees.append(
                        Employee(
                            name=f"Police Officer {i}"
                        )
                    )

                db.add_all(employees)
                db.commit()
                
            
            if db.query(Court).count() == 0:

                courts = []

                for i in range(1, 31):

                    courts.append(
                        Court(
                            name=f"District Court {i}"
                        )
                    )

                db.add_all(courts)
                db.commit()


    except Exception as e:

        db.rollback()
        print("Error while seeding:")
        print(e)


    finally:

        db.close()



if __name__ == "__main__":
    seed_database()