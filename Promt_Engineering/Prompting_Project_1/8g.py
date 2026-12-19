import google.generativeai as genai
# #pip install -U google-generativeai
# # Configure Gemini API Key
genai.configure(api_key="YOUR_GOOGLE_API_KEY")

# Load Gemini model
model = genai.GenerativeModel("gemini-3.1-flash-lite")

def retriever_info(query):
    # Dummy implementation
    return "about Elon Musk"

def rag_query(query):

    retrieved_info = retriever_info(query)

    augmented_prompt = (
        f"User query: {query}\n"
        f"Retrieved information: {retrieved_info}"
    )

    response = model.generate_content(
        augmented_prompt,
        generation_config={
            "temperature": 0.2,
            "top_p": 1,
            "max_output_tokens": 150
        }
    )

    return response.text.strip()

# Example usage
query = "Tell me about Elon Musk"

response = rag_query(query)

print(response)


# import google.generativeai as genai
# #pip install -U google-generativeai
# #Configure Gemini API Key
# genai.configure(api_key="YOUR_GOOGLE_API_KEY")
# for m in genai.list_models():
#     if "generateContent" in m.supported_generation_methods:
#         print(m.name)