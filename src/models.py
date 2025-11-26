from typing import Optional
from pydantic import BaseModel, HttpUrl

class Term(BaseModel):
    title: str
    definition: str
    source_link: Optional[HttpUrl] = None


class TermUpdate(BaseModel):
    definition: Optional[str] = None
    source_link: Optional[HttpUrl] = None
