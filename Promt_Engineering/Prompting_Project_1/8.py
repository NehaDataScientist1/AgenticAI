import openai
#pip install --upgrade openai
from openai import OpenAI

# Create client
client = OpenAI(
    api_key="YOUR_GROQ_API_KEY"

)

def retriever_info(query):
    # Dummy implementation
    return "about Elon Musk"

def rag_query(query):

    retrieved_info = retriever_info(query)

    augmented_prompt = (
        f"User query: {query}\n"
        f"Retrieved information: {retrieved_info}"
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": augmented_prompt
            }
        ],
        max_tokens=150,
        temperature=0.2,
        top_p=1
    )

    return response.choices[0].message.content.strip()


# Example usage
query = "Tell me about Elon Musk"

response = rag_query(query)

print(response)