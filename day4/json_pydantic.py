# ============================
# Required Libraries Import
# ============================

# Environment variables access karne ke liye
import os

# File/Folder path handle karne ke liye
from pathlib import Path

# .env file load karne ke liye
from dotenv import load_dotenv

# Groq API use karne ke liye
from groq import Groq


# ============================
# Load API Key
# ============================

# .env file load karo
load_dotenv()

# .env file se API Key nikalo
my_api_key = os.getenv("GROQ_API_KEY")

# Agar API key nahi mili to error de do
if not my_api_key:
    raise ValueError("API key kaha hai bhai")

# API client banao
client = Groq(api_key=my_api_key)


# ============================
# Model Select Karo
# ============================

model = "llama-3.3-70b-versatile"
role = "user"


# ======================================================
# Pydantic Model (Expected Output Structure)
# ======================================================

from pydantic import BaseModel


# AI se kis format me data chahiye
class Ticket(BaseModel):

    # Customer ka naam
    name: str

    # Customer ki email
    email: str

    # Customer ka issue/problem
    issue: str


# Pydantic model ko JSON Schema me convert karo
schema = Ticket.model_json_schema()


# ======================================================
# AI ko bolo ki output JSON me hi de
# ======================================================

response_format = {
    "type": "json_object"
}


# ======================================================
# System Prompt
# ======================================================

# AI ko instruction diya ja raha hai
# Ki sirf diye hue schema ke according JSON return kare

system_prompt = f"""
Extract the personal information from the ticket strictly based on this schema and give a json output.

{schema}
"""


# System Message
message_system = {
    "role": "system",
    "content": system_prompt
}


# ======================================================
# Customer Ticket
# ======================================================

text = """
Hello My name is Pratyush.
Yesterday I broke up with my girlfriend Sheetal.
I have an iPhone which is not working at all.
My address is Delhi.
My email is abc@gmail.com.
My contact number is 82134
"""


# AI ko actual task diya ja raha hai
prompt = f"""
This is a customer ticket.
Please extract the personal information from this.

{text}
"""


# User Message
message = {
    "role": role,
    "content": prompt
}


# Messages List
messages = [message_system, message]


# ======================================================
# API Call
# ======================================================

response = client.chat.completions.create(

    model=model,

    messages=messages,

    # JSON format me output mang rahe hain
    response_format=response_format
)


# AI ka JSON response
answer = response.choices[0].message.content

print(answer)


# ======================================================
# JSON ko Python Dictionary me Convert Karo
# ======================================================

import json

raw_json = answer

# JSON String -> Python Dictionary
data_file = json.loads(raw_json)


# ======================================================
# Dictionary -> Ticket Object
# ======================================================

ticket = Ticket(**data_file)


# ======================================================
# Individual Values Access
# ======================================================

print(ticket.name)

print(ticket.email)

print(ticket.issue)