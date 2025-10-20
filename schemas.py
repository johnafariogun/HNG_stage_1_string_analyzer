from pydantic import BaseModel, Field
from typing import Dict, Optional, List, Any

class StringRequest(BaseModel):
    value: str = Field(..., description="The string to analyze")

class StringProperties(BaseModel):
    length: int
    is_palindrome: bool
    unique_characters: int
    word_count: int
    sha256_hash: str
    character_frequency_map: Dict[str, int]

class StringResponse(BaseModel):
    id: str
    value: str
    properties: StringProperties
    created_at: str

class FilteredStringsResponse(BaseModel):
    data: List[StringResponse]
    count: int
    filters_applied: dict

class NaturalLanguageResponse(BaseModel):
    data: List[StringResponse]
    count: int
    interpreted_query: Dict[str, Any]
