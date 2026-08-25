from typing import Literal
from pydantic import BaseModel, Field

Risk = Literal["LOW", "MEDIUM", "HIGH", "BLOCKED"]

class QueryRequest(BaseModel):
    query: str = Field(min_length=1, max_length=500)

class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=300)
    root: str | None = None

class ExplainRequest(BaseModel):
    command: str = Field(min_length=1, max_length=500)

class ExecuteRequest(BaseModel):
    command: str = Field(min_length=1, max_length=500)
    confirmed: bool = False
