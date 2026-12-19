from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
#from langchain.chat_models import ChatOpenAI

import os
os.environ["OPENAI_API_KEY"] = "sb06gvE7WJBYU2j2JNBiiJyT1cNkIu1fYgz_OaE-1oNDH8j50FkaSPD7OhqNywSvmxOExxKV_X3eY0VPj3utbTA0-wdl5jTC_3NooR8IAYA"
#os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

## Prompt Template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","I am chatbot. I am hear to assist you. Please type your queries"),
        ("user","Question:{question}")
    ]
)

# openAI LLm 
llm=ChatOpenAI(model="gpt-5.1", temperature=0.2)
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

response = chain.invoke('ask me anything: what is difference between genrerative ai vs agetic ai')

print(response)

