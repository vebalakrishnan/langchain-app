# Track the raw OpenAI client with wrap_openai
# If you call OpenAI directly (without LangChain), wrap the client once and every call is traced.

from openai import OpenAI
from langsmith.wrappers import wrap_openai

# wrap_openai is the ONLY change needed for tracking. insteadof chat 
client = wrap_openai(OpenAI())

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Say hello in one word."}],
)

print(response.choices[0].message.content)