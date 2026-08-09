# os module environment variables access karne ke liye
import os

# Path module file/folder path handle karne ke liye
from pathlib import Path

# .env file ko load karne ke liye
from dotenv import load_dotenv

# Groq AI API use karne ke liye
from groq import Groq


# .env file load karo
load_dotenv()

# .env file se GROQ_API_KEY nikalo
my_api_key = os.getenv("GROQ_API_KEY")


# Agar API key nahi mili to program yahin stop ho jayega
if not my_api_key:
    raise ValueError("API key kaha hai bhai")


# API key ki help se Groq client banao
client = Groq(api_key=my_api_key)


# Kaunsa model use karna hai
model = "llama-3.3-70b-versatile"

# Message ka role define karo
role = "user"


# =======================
# 3 Different Prompts
# =======================

prompt1 = "Hi!"
prompt2 = "Explain time travel in Detail but under 100 words"
prompt3 = "Write a 1000 word essay on Machine learning"


# Sare prompts ko ek list me store kar diya
prompts = [prompt1, prompt2, prompt3]


# List ke har prompt ke liye loop chalega
for prompt in prompts:

    # Har prompt ke liye ek message dictionary banao
    message = {
        "role": role,
        "content": prompt
    }

    # API messages list accept karti hai
    messages = [message]

    # Groq API ko request bhejo
    # max_tokens = AI maximum kitne tokens ka answer de sakta hai
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=50
    )

    # Response ke token usage ko alag variable me store karo
    usage = response.usage

    # Token details aur finish reason print karo
    print(
        f"Prompt: {prompt} --> "
        f"Prompt Tokens: {usage.prompt_tokens} "
        f"Completion Tokens: {usage.completion_tokens} "
        f"Total Tokens: {usage.total_tokens} "
        f"Finish Reason: {response.choices[0].finish_reason}"
    )