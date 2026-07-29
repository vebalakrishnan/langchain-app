from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langsmith import traceable
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

prompt = ChatPromptTemplate.from_template("Explain {topic} in one simple sentence.")
model = ChatOpenAI(model="gpt-4o-mini")
chain = prompt | model | StrOutputParser()

# This run is automatically recorded in LangSmith.
print(chain.invoke({"topic": "LangSmith"}))

# Track your OWN functions with @traceable
# @traceable
# def make_greeting(name):
#     return f"Hello {name}, welcome to GenAI!"

# # This call is now recorded in LangSmith as its own step.
# print(make_greeting("Venkat"))

