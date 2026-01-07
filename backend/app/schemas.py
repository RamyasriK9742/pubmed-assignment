
from pydantic import BaseModel
from typing import List, Optional

class PublicationDetail(BaseModel):
    pmid: str
    title: Optional[str]
    abstract: Optional[str]
    authors: List[str]
    journal: Optional[str]
    year: Optional[str]
    mesh_terms: List[str]
    external_link: Optional[str]
