from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
#from .models.model import Product
import os
from dotenv import load_dotenv


# MySQL Database URL
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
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

