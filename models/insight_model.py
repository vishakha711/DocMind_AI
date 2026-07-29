from pydantic import BaseModel, Field

class InsightList(BaseModel):
    insights: list[str] = Field(
        description="A list containing exactly 10 key insights from the document."
    )