import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# -------------------------------------
# .env file se environment variables load karo
# -------------------------------------
load_dotenv()

# GROQ API Key ko environment variable se fetch karo
my_api_key = os.getenv("GROQ_API_KEY")

# Agar API key nahi mili to program yahi stop kar do
if not my_api_key:
    raise ValueError("API key kaha hai bhai")

# Groq client initialize karo
client = Groq(api_key=my_api_key)

# LLM model select karo
model = "llama-3.3-70b-versatile"

# User ka prompt
prompt = "Explain how internet works."

# User message dictionary banao
message = {
    "role": "user",
    "content": prompt
}

# Messages list me store karo
messages = [message]

# ======================================================
# Normal Response (Without Streaming)
# ======================================================
# Agar pura answer ek saath chahiye to ye code use karo

# response = client.chat.completions.create(
#     model=model,
#     messages=messages
# )
#
# # LLM ka answer extract karo
# answer = response.choices[0].message.content
#
# # Final answer print karo
# print(answer)

# ======================================================
# Streaming Response
# ======================================================
# Streaming me answer thoda-thoda karke aata hai,
# bilkul ChatGPT ki tarah typing effect ke saath.

stream = client.chat.completions.create(
    model=model,
    messages=messages,
    stream=True
)

# Stream ke har chunk ko read karo
for chunk in stream:

    # Har chunk me jo naya text aata hai usse extract karo
    content = chunk.choices[0].delta.content

    # Agar content empty nahi hai to print karo
    if content:
        # end="" -> Next line me nahi jayega
        # flush=True -> Turant screen par show karega
        print(content, end="", flush=True)