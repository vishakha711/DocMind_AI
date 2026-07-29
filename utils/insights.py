from models.insight_model import InsightList
def generate_insights(context, llama):

    prompt = f"""
You are an expert document analyst.

Read the following document carefully and extract
the most important insights.

Document:

{context}

Instructions:

1. Generate exactly 10 key insights.
2. Each insight should be one concise sentence.
3. Do not repeat information.
4. Do not add information that is not present in the document.
5. Use only the provided document.
"""

    result = llama.structured_generate(
        prompt,
        InsightList
    )

    return result.insights