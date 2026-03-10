# import modules
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Create database url => 
# mysql+pymysql://username:password@host:port/db_name
username = 'root'
password = 'root'
host = 'localhost'
port = '3306'
db_name = 'prudhvi_db'
DATABASE_URL = f'mysql+pymysql://{username}:{password}@{host}:{port}/{db_name}'

# Create Engine
engine = create_engine(DATABASE_URL)

# Make Session Factory
Local_session = sessionmaker(bind=engine, autoflush = False)

# Declare Base Class
Base = declarative_base()

# Provide Session
def get_db():
    db = Local_session()
    try:
        return db
    finally:
        db.close()