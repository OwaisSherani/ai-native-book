from typing import List, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class TextbookContent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    chapter_id: str
    section_id: str
    content_text: str
    embedding: List[float] # Will be dynamically populated by embedding service
    source_url: str
    language: str = "en"

class UserPreference(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    language_preference: str = "en"
    personalization_settings: dict = {} # e.g., {"difficulty_level": "beginner"}

class ChatbotQuery(BaseModel):
    query_id: UUID = Field(default_factory=uuid4)
    user_id: Optional[UUID] = None
    query_text: str
    timestamp: float # Unix timestamp
    context_text: Optional[str] = None
    response_id: Optional[UUID] = None

class ChatbotResponse(BaseModel):
    response_id: UUID = Field(default_factory=uuid4)
    query_id: UUID
    response_text: str
    source_references: List[str] = []
    timestamp: float # Unix timestamp
