from models.answer_model import QuestionAnswerList

def generate_answers(context, questions, llama):
    # Convert question list into numbered text
    question_text = "\n".join(
        f"{i+1}. {question}"
        for i, question in enumerate(questions)
    )

    prompt = f"""
You are an expert educator.

Answer the following questions using ONLY the
provided document.

Document:

{context}

Questions:

{question_text}

Instructions:

1. Answer every question.
2. Answers should be clear and concise.
3. Do NOT invent information.
4. If the answer is not present in the document,
   write:
   "This information is not available in the document."
5. Return the output using the required structured format.
"""

    result = llama.structured_generate(
        prompt,
        QuestionAnswerList
    )

    return result.qa_pairs