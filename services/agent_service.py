from dotenv import load_dotenv
from groq import Groq

import os

from utils.convert import list_to_dataframe

load_dotenv()

def run_agent(question, data=None, data_context="", model="openai/gpt-oss-120b"):
    data = list_to_dataframe(data)

    client = Groq(
        api_key=os.environ.get("GROQ_API_KEY"),
    )

    system_prompt = """Generate a answer that:
    - Use only the variables from the dataframe"""

    user_message = f"{data_context}\nAvalilable dataframe: {data["df"] if data else None}\n\nTask: {question}"

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        model=model
    )

    response = chat_completion.choices[0].message.content
    return response.strip()