import streamlit as st
import google.generativeai as genai
#streamlit run app.py
#pip install streamlit google-generativeai
# --------------------------------
# CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Gemini RAG App",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Prompt Engineering Using Gemini")

# Gemini API Key input
api_key = st.text_input(
    "🔑 Enter your Gemini API Key",
    type="password"
)

if api_key:

    # Configure Gemini
    genai.configure(api_key=api_key)

    # --------------------------------
    # Dummy Retriever Function
    # --------------------------------
    def retriever_info(query):

        # Here you can connect:
        # - Vector DB
        # - PDF Retriever
        # - Pinecone
        # - FAISS
        # - ChromaDB

        return "Explain about India's economy."

    # --------------------------------
    # Main RAG Function
    # --------------------------------
    def rag_query(query):

        retrieved_info = retriever_info(query)

        augmented_prompt = (
            f"User query: {query}. "
            f"Retrieved information: {retrieved_info}"
        )

        # Use available Gemini model
        model_name = "models/gemini-3.1-flash-lite"

        # Alternative:
        # model_name = "models/gemini-pro"

        model = genai.GenerativeModel(model_name)

        response = model.generate_content(
            augmented_prompt,

            generation_config={
                # "temperature": 1.0,
                # "max_output_tokens": 1000,
                # "top_p": 1.0,
                # "top_k": 50,
                # "stop_sequences": ["End"]

                "temperature": 0,
                "max_output_tokens": 1000,
                "top_p": 0,
                "top_k": 10,
                "stop_sequences": ["End"]
            }
        )

        return response.text.strip()

    # --------------------------------
    # UI SECTION
    # --------------------------------

    query = st.text_area(
        "💬 I am bot:",
        "How may I help you"
    )

    if st.button("🔍 Generate Response"):

        if not query.strip():

            st.warning("Please enter a query first.")

        else:

            with st.spinner("Generating response..."):

                try:

                    answer = rag_query(query)

                    st.success("✅ Response Generated!")

                    st.markdown(f"**Answer:**\n\n{answer}")

                except Exception as e:

                    st.error(f"Error: {e}")
else:
    st.info("PLease enter your GEMINI API KEY to begin...")


##### python -m streamlit run "gemini_prompt.py"  ####

#OUTPUT:
#C:\Users\user\.gemini\antigravity\scratch\svm_algorithm