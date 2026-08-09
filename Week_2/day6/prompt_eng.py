import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"


def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    ans = response.choices[0].message.content
    return ans


bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company.

#TASK
You have to classify the issue into a category.

#CONSTRAINT
You have to classify the issue into one of three categories:
billing, technical, return.

#OUTPUT FORMAT
Your answer should be one word only.
The word must be one of:
billing, technical, return.

#EXAMPLE
If a user wants a refund, then the category is return.

#FALLBACK
If the issue is unrelated to the categories above, answer:
OTHER

This is a user complaint:
My laptop is not working.
"""

print(llm_ans(bad_prompt))