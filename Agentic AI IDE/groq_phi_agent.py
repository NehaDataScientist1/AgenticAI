import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq

# Load environment variables from .env
load_dotenv()

# Pass key explicitly to verify it loaded
agent = Agent(
    model=Groq(
        id="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY")
    ),
    markdown=True
)

agent.print_response("about nvidia stock")


# import os
# from dotenv import load_dotenv
# from groq import Groq

# load_dotenv()

# key = os.getenv("GROQ_API_KEY")
# print("Key prefix:", key[:10], "| length:", len(key))

# client = Groq(api_key=key)
# print("Base URL:", client.base_url)

# resp = client.chat.completions.create(
#     model="llama-3.1-8b-instant",
#     messages=[{"role": "user", "content": "hello"}]
# )
# print(resp.choices[0].message.content)



# models = client.models.list()
# for m in models.data:
#     print(m.id)