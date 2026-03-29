import os
from dotenv import load_dotenv

from auth.service import SECRET_KEY

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")