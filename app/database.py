from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import declarative_base, sessionmaker

# DATABASE_URL = "postgresql+psycopg2://username:password@localhost:5432/store_db"
# PostgreSQL connection
DB_HOST = "10.0.0.7"
DB_PORT = 5434
DB_DATABASE = "StoreManagement"
DB_USERNAME = "postgres"
DB_PASSWORD = "IwmIct2025"

DATABASE_URL = f"postgresql+psycopg2://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_DATABASE}"

# SQLAlchemy engine
engine = create_engine(DATABASE_URL)  
# SessionLocal for dependency injection
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Metadata for table reflection
metadata = MetaData()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


