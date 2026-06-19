from app.core.config import settings
from sqlalchemy import create_engine

print(settings.database_url)

engine = create_engine(settings.database_url)

with engine.connect() as conn:
    print("✅ Connected successfully")