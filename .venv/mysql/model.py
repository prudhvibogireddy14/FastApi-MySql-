# import modules
from mysql.mysql import Base
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime

# define model
class User(Base):
    # define table
    __tablename__ = 'user'
    # define attributes
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_deleted = Column(Boolean, default=False)
