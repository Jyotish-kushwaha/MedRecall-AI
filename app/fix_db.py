import sys
from sqlalchemy import text
from db.sessions import engine

def fix_db():
    with engine.begin() as conn:
        try:
            conn.execute(text('ALTER TABLE visits DROP CONSTRAINT visits_doctor_id_fkey'))
            print('Dropped old visits constraint')
        except Exception as e:
            print('Could not drop visits constraint:', e)
            
        try:
            conn.execute(text('ALTER TABLE visits ADD CONSTRAINT visits_doctor_id_fkey FOREIGN KEY (doctor_id) REFERENCES users(id) ON DELETE CASCADE'))
            print('Added new visits constraint pointing to users(id)')
        except Exception as e:
            print('Could not add new visits constraint:', e)

if __name__ == '__main__':
    fix_db()
