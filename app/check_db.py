import sys
try:
    from db.sessions import engine
    from db.base import Base
    from sqlalchemy import inspect
    from auth.models import User
    from patient.models import Patient
    from visits.models import Visit, Prescription
    print("Imports successful")
except Exception as e:
    print(f"Import failed: {e}")
    sys.exit(1)

try:
    Base.metadata.create_all(bind=engine)
    print("Table creation successful")
except Exception as e:
    print(f"Table creation failed: {e}")

inspector = inspect(engine)
tables = inspector.get_table_names()
print(f"Tables in database: {tables}")

if 'prescriptions' in tables:
    print("SUCCESS: prescriptions table exists.")
else:
    print("FAILURE: prescriptions table does not exist.")
