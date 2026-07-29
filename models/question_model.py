from pydantic import BaseModel, Field

class QuestionList(BaseModel):
    questions: list[str] = Field(
        description="List of exactly 10 important questions."
    )