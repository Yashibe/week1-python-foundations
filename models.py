from pydantic import BaseModel, Field

class RepoSummary(BaseModel):
    name: str
    language: str | None = None
    stars: int = Field(alias="stargazers_count", ge=0) 
    url: str = Field(alias="html_url")
