from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class InteractionCreate(BaseModel):
    hcp_id: int
    hcp_name: str
    interaction_date: datetime
    interaction_type: str
    products_discussed: List[str]
    notes: str
    created_by: str = "sales_rep"

class InteractionUpdate(BaseModel):
    hcp_name: Optional[str] = None
    interaction_date: Optional[datetime] = None
    interaction_type: Optional[str] = None
    products_discussed: Optional[List[str]] = None
    notes: Optional[str] = None
    summary: Optional[str] = None
    sentiment: Optional[str] = None
    follow_up_required: Optional[str] = None
    follow_up_date: Optional[datetime] = None

class InteractionResponse(BaseModel):
    id: int
    hcp_id: int
    hcp_name: str
    interaction_date: datetime
    interaction_type: str
    products_discussed: List[str]
    notes: str
    summary: Optional[str] = None
    sentiment: Optional[str] = None
    follow_up_required: Optional[str] = None
    follow_up_date: Optional[datetime] = None
    created_by: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ChatMessage(BaseModel):
    message: str
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    tool_used: Optional[str] = None
    data: Optional[dict] = None

class HCPCreate(BaseModel):
    name: str
    specialty: Optional[str] = None
    hospital: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class HCPResponse(BaseModel):
    id: int
    name: str
    specialty: Optional[str] = None
    hospital: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
