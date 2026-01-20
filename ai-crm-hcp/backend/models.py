from sqlalchemy import Column, Integer, String, DateTime, Text, JSON
from datetime import datetime
from database import Base

class HCP(Base):
    __tablename__ = "hcps"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialty = Column(String)
    hospital = Column(String)
    email = Column(String)
    phone = Column(String)
    address = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, nullable=False)
    hcp_name = Column(String, nullable=False)
    interaction_date = Column(DateTime, nullable=False)
    interaction_type = Column(String, nullable=False)  # Visit, Call, Email, Conference
    products_discussed = Column(JSON)  # List of products
    notes = Column(Text)
    summary = Column(Text)  # AI-generated summary
    sentiment = Column(String)  # Positive, Neutral, Negative
    follow_up_required = Column(String)  # Yes, No
    follow_up_date = Column(DateTime)
    created_by = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
