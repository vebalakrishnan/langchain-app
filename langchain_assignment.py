from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Create the OpenAI model
llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)

# Create a prompt template
prompt = ChatPromptTemplate.from_template("Answer the following question:\n\n{question}"
)

# Output parser
parser = StrOutputParser()

# Create the chain
chain = prompt | llm | parser

# Input
user_question = "Tell me a fun fact about Tamil Nadu"

# Invoke the chain
response = chain.invoke(
    {"question": user_question}
)

print("Question:")
print(user_question)

print("\nAnswer:")
print(response)