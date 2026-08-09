import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

# -----------------------------
# .env file se environment variables load karo
# -----------------------------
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

# -----------------------------
# Sample Job Description
# -----------------------------
JD = """
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

# -----------------------------
# Sample Resume
# -----------------------------
RESUME = """
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

# =====================================================
# Generic Function -> LLM ko prompt bhejne ke liye
# =====================================================
def ask_llm(system_prompt, user_prompt):

    # System prompt define karo
    sys_msg = {
        "role": "system",
        "content": system_prompt
    }

    # User prompt define karo
    user_msg = {
        "role": "user",
        "content": user_prompt
    }

    # Dono messages ek list me daal do
    messages = [sys_msg, user_msg]

    # LLM se response lo
    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    # Sirf answer extract karo
    answer = response.choices[0].message.content

    return answer


# =====================================================
# STEP 1 -> Resume se skills extract karo
# =====================================================
def step1_res_extract(RESUME):

    print("STEP 1 : Resume Skill Extraction")

    # LLM ko bataya ja raha hai ki kya kaam karna hai
    system_prompt = """
    You are a professional HR assistant.

    Extract the skills from the candidate's resume.

    Only return the skills.
    Do not invent any skills.

    Output Format:
    Skills should be separated by commas.
    """

    # Resume ko user prompt me bhejo
    user_prompt = f"""
    Extract the skills from this resume:

    {RESUME}
    """

    # LLM ka answer return karo
    return ask_llm(system_prompt, user_prompt)


# =====================================================
# STEP 2 -> Job Description se skills extract karo
# =====================================================
def step2_JD_extract(JD):

    print("STEP 2 : JD Skill Extraction")

    system_prompt = """
    You are a professional HR assistant.

    Extract the skills from the Job Description.

    Only return the skills.
    Do not invent any skills.

    Output Format:
    Skills should be separated by commas.
    """

    user_prompt = f"""
    Extract the skills from this JD:

    {JD}
    """

    return ask_llm(system_prompt, user_prompt)


# =====================================================
# STEP 3 -> Candidate aur JD ka comparison
# =====================================================
def step3_match(candidate, jd):

    print("STEP 3 : Skill Matching")

    system_prompt = """
    You are a professional HR assistant.

    Compare the candidate skills with the Job Description skills.

    Give:
    1. Match Score (1-100)
    2. Short Verdict
    """

    user_prompt = f"""
    Compare the skills.

    JD Skills:
    {jd}

    Candidate Skills:
    {candidate}
    """

    return ask_llm(system_prompt, user_prompt)


# =====================================================
# Main Program
# =====================================================

# Resume se candidate skills nikalo
candidate = step1_res_extract(RESUME)

print("\nCandidate Skills:")
print(candidate)

# Thoda delay taaki output readable rahe
sleep(2)

# JD se required skills nikalo
jd = step2_JD_extract(JD)

print("\nJD Skills:")
print(jd)

sleep(2)

# Candidate aur JD ka matching score nikalo
score = step3_match(candidate, jd)

print("\nFinal Result:")
print(score)