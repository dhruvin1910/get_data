from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
#from .models.model import Product


# MySQL Database URL
DATABASE_URL = "mysql+pymysql://md:123456789@localhost:3306/rapid_api_db"
# Create engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Session
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

# Base class
Base = declarative_base()

