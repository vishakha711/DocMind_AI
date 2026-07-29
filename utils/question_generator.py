from models.question_model import QuestionList


def generate_questions(context, llama):

    prompt = f"""
You are an expert educator.

Read the following document carefully.

Document:

{context}

Instructions:

1. Generate exactly 10 important questions.
2. Questions should cover the most important concepts.
3. Questions should be suitable for interviews or exams.
4. Do not generate duplicate questions.
5. Return the output as a structured list of questions.
"""

    result = llama.structured_generate(
        prompt,
        QuestionList
    )

    return result.questions