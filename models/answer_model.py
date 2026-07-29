from pydantic import BaseModel, Field


class QuestionAnswer(BaseModel):
    question: str = Field(
        description="A question generated from the document."
    )

    answer: str = Field(
        description="Answer to the generated question."
    )


class QuestionAnswerList(BaseModel):
    qa_pairs: list[QuestionAnswer] = Field(
        description="List containing exactly 10 question-answer pairs."
    )