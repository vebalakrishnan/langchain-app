from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

import pip

load_dotenv()

# A small, free, popular embedding model
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

print("Embedding model is ready!")

# api_key = os.getenv("OPENAI_API_KEY")

# # A small, cheap, high-quality OpenAI embedding model
# openai_embeddings = OpenAIEmbeddings(model="text-embedding-3-small", api_key = api_key)

# print("OpenAI embedding model is ready!")

text = "I love programming in Python."

vector = embeddings.embed_query(text)

print("How many numbers in this vector?", len(vector))
print("First 5 numbers:", vector[:5])