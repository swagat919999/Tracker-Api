from sqlalchemy import Column, Integer, String, DateTime, Boolean
from database import Base
from datetime import datetime

class UserBehavior(Base):
    __tablename__ = "user_behavior"

    id = Column(Integer, primary_key=True, index=True)
    visitor_id = Column(String(100))
    page_url = Column(String(255))
    action = Column(String(100))
    timestamp = Column(DateTime, default=datetime.utcnow)

class UserEmail(Base):
    __tablename__ = "user_email"

    id = Column(Integer, primary_key=True, index=True)
    visitor_id = Column(String(100))
    email = Column(String(150))
    consent = Column(Boolean, default=True)
