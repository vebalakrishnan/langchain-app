from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Create the three pieces
# 1. Prompt: a template with a blank {topic} to fill in
prompt = ChatPromptTemplate.from_template("Explain {topic} in one simple sentence.")

# 2. Model: the OpenAI chat model
model = ChatOpenAI(model="gpt-4o-mini")

# 3. Output parser: turn the model's reply into plain text
output_parser = StrOutputParser()

print("All three pieces are ready!")

# Join them into a chain
chain = prompt | model | output_parser
print("Chain is ready!")

# Run the chain
answer = chain.invoke({"topic": "Python"})
print(answer)

# You can keep adding steps. Here we make a chain that first writes a tip, and the | still joins everything in order.
# tip_prompt = ChatPromptTemplate.from_template(
#     "Give one short, friendly tip for a beginner learning {skill}."
# )
# tip_chain = tip_prompt | model | output_parser
# print(tip_chain.invoke({"skill": "Python"}))