from models.summary_model import Summary
def generate_summary(retriever, llama):

    # Retrieve relevant chunks
    documents = retriever.invoke(
        "Provide an overall summary of this document."
    )

    # Combine retrieved chunks
    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    # Prompt
    prompt = f"""
You are an expert document summarizer.
Your task is to summarize the following document.

Document:
{context}

Instructions:

1. Keep the summary between 150 and 250 words.
2. Cover all important topics.
3. Use simple English.
4. Do not invent information.
5. Only use the provided context.
"""

    # Generate summary
    result = llama.structured_generate(
        prompt,
        Summary
    )

    return result.summary