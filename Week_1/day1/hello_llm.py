# os module environment variables access karne ke liye use hota hai
import os

# Path file/folder ke path ko handle karne ke liye use hota hai
from pathlib import Path

# .env file se environment variables load karne ke liye
from dotenv import load_dotenv

# Groq API use karne ke liye Groq library import kar rahe hain
from groq import Groq


# .env file ko load karo taki uske andar ke variables access ho sake
load_dotenv()

# .env file se GROQ_API_KEY naam ka API key nikalo
my_api_key = os.getenv("GROQ_API_KEY")


# Agar API key nahi mili to program yahin error dekar ruk jayega
if not my_api_key:
    raise ValueError("API key kaha hai bhai")


# API key ki help se Groq client banao
client = Groq(api_key=my_api_key)


# Kaunsa AI model use karna hai
model = "llama-3.3-70b-versatile"

# Message kis role se bhejna hai
# user -> User ka question
# assistant -> AI ka answer
# system -> AI ko instructions dene ke liye
role = "user"

# AI se jo question puchna hai
prompt = "who is Hardik Pandya"


# Ek message dictionary banao
# Isme role aur content (question) store hota hai
message = {
    "role": role,
    "content": prompt
}


# API multiple messages accept karti hai
# Isliye message ko list ke andar rakhte hain
messages = [message]


# Groq API ko request bhejo
response = client.chat.completions.create(
    model=model,
    messages=messages
)


# API ka pura response print karo
# Isme bahut saari information hoti hai
print(response)

print("#######################################")


# Sirf AI ka final answer nikalo
answer = response.choices[0].message.content

# Final answer print karo
print(answer)