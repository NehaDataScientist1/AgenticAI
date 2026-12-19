import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq

# Load environment variables from .env
load_dotenv()

# Pass key explicitly to verify it loaded
agent = Agent(
    model=Groq(
        id="openai/gpt-oss-20b",
        api_key="YOUR_GROQ_API_KEY"
    ),
    markdown=True
)

agent.print_response("about nvidia stock")