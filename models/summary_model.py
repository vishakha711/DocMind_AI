from pydantic import BaseModel, Field
class Summary(BaseModel):
    summary: str = Field(
        description="A concise summary of the uploaded document."
    )