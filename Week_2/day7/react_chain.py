import os
from pathlib import Path
from time import sleep
from dotenv import load_dotenv
from groq import Groq
import re

# .env file se API key load karo
load_dotenv()

# Environment variable se GROQ API key nikalo
my_api_key = os.getenv("GROQ_API_KEY")

# Agar API key nahi mili to program yahi stop ho jayega
if not my_api_key:
    raise ValueError("API key kaha hai bhai")

# Groq client initialize karo
client = Groq(api_key=my_api_key)

# Kaunsa model use karna hai
model = "llama-3.3-70b-versatile"


# ------------------ TOOL 1 ------------------
# Product ki price return karega
def get_product_price(product):

    if product == 'iPhone 17':
        return 1000

    elif product == "iPhone 15":
        return 500

    else:
        return 0


# ------------------ TOOL 2 ------------------
# Simple calculator jo expression evaluate karega
def calculator(expression):

    try:
        return eval(expression)

    except:
        return "calc error!"


# Saare available tools ek dictionary me store kiye
tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}


# ------------------ SYSTEM PROMPT ------------------
# Agent ko bataya ja raha hai ki uske paas kaunse tools available hain
system_prompt = """
You are a shopping assistant.

You have these tools:

get_product_price(product)
calculator(expression)

IMPORTANT:

Call tools exactly like these examples:

Action: get_product_price("iPhone 17")
Action: calculator("5000 - 1000")

Never write:
get_product_price(product="iPhone 17")

Never write:
calculator(expression="5000 - 1000")

Follow these rules:

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. After writing an Action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the Final Answer.

Format:

Thought: what you need to do
Action: tool_name(argument)

When finished:

Final Answer: your answer
"""


# ------------------ AGENT ------------------
def run_agent(question):

    # Initial conversation memory
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # Maximum 5 steps tak agent chalega
    for step in range(5):

        print("\n------------------")
        print("STEP", step + 1)
        print("------------------")

        # LLM ko current conversation bhejo
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )

        # LLM ka answer nikalo
        answer = response.choices[0].message.content

        # LLM ka response print karo
        print(answer)

        # Agar Final Answer aa gaya to loop stop
        if "Final Answer:" in answer:
            break

        # ------------------ ACTION PARSE ------------------
        # Action line se tool name aur argument extract karo
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        if match:

            # Tool ka naam nikalo
            tool_name = match.group(1)

            # Tool ka input nikalo
            tool_input = match.group(2)

            # Extra spaces remove karo
            tool_input = tool_input.strip()

            # Quotes remove karo
            tool_input = tool_input.strip('"')

            # ------------------ TOOL EXECUTION ------------------
            # Check karo tool available hai ya nahi
            if tool_name in tools:

                # Dictionary se tool function nikalo
                tool = tools[tool_name]

                # Tool execute karo
                observation = tool(tool_input)

            else:

                # Agar tool exist nahi karta
                observation = "Tool not found"

            # Tool ka output print karo
            print("Observation:", observation)

            # Assistant ka previous response memory me save karo
            messages.append({
                "role": "assistant",
                "content": answer
            })

            # Tool ka result LLM ko Observation ke form me bhejo
            messages.append({
                "role": "user",
                "content": "Observation: " + str(observation)
            })

            # Rate limit avoid karne ke liye wait karo
            sleep(5)


# ------------------ USER PROMPT ------------------
prompt = """
I have 5000 rupees.
What is the price of an iphone 17?
and how much money will I have left?
"""

# Agent start karo
run_agent(prompt)