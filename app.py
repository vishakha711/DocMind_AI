
import streamlit as st

from utils.pdf_loader import extract_text_from_pdf
from utils.text_cleaner import clean_text
from utils.chunker import split_text
from utils.vector_store import create_vector_store
from utils.retriever import get_retriever
from utils.llama_engine import LlamaEngine

from utils.summary import generate_summary
from utils.insights import generate_insights
from utils.question_generator import generate_questions
from utils.answer_generator import generate_answers


# -----------------------------
# Streamlit Page Configuration
# -----------------------------
st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocMind AI")
st.markdown(
    "### Intelligent PDF Analysis using Llama, Transformers and RAG"
)

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    with st.spinner("Analyzing PDF... Please wait."):

        # -----------------------------
        # Extract Text
        # -----------------------------
        raw_text = extract_text_from_pdf(uploaded_file)

        if raw_text.strip() == "":
            st.error("Unable to extract text from PDF.")
            st.stop()

        # -----------------------------
        # Clean Text
        # -----------------------------
        cleaned_text = clean_text(raw_text)

        # -----------------------------
        # Split into Chunks
        # -----------------------------
        chunks = split_text(cleaned_text)

        if len(chunks) == 0:
            st.error("No text chunks created.")
            st.stop()

        # -----------------------------
        # Create Vector Store
        # -----------------------------
        vector_store = create_vector_store(chunks)

        # -----------------------------
        # Create Retriever
        # -----------------------------
        retriever = get_retriever(vector_store)

        # -----------------------------
        # Initialize Llama
        # -----------------------------
        llama = LlamaEngine()

        # -----------------------------
        # Generate Summary
        # -----------------------------
        summary = generate_summary(
            retriever,
            llama
        )

        # -----------------------------
        # Retrieve Context
        # -----------------------------
        documents = retriever.invoke(
            "Analyze the complete document."
        )

        context = "\n\n".join(
            doc.page_content
            for doc in documents
        )

        # -----------------------------
        # Generate Insights
        # -----------------------------
        insights = generate_insights(
            context,
            llama
        )

        # -----------------------------
        # Generate Questions
        # -----------------------------
        questions = generate_questions(
            context,
            llama
        )

        # -----------------------------
        # Generate Answers
        # -----------------------------
        answers = generate_answers(
            context,
            questions,
            llama
        )

    st.success("Analysis Completed Successfully!")

    # ==========================================
    # Summary
    # ==========================================

    st.header("📝 Summary")

    st.write(summary)

    st.divider()

    # ==========================================
    # Key Insights
    # ==========================================

    st.header("💡 Key Insights")

    for i, insight in enumerate(insights, start=1):
        st.markdown(f"**{i}.** {insight}")

    st.divider()

    # ==========================================
    # Questions & Answers
    # ==========================================

    st.header("❓ Top 10 Questions with Answers")

    for i, qa in enumerate(answers, start=1):

        with st.expander(f"Question {i}"):

            st.markdown(
                f"**Question:** {qa.question}"
            )

            st.markdown(
                f"**Answer:** {qa.answer}"
            )