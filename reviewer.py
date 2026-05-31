import os
import json
from groq import Groq
from dotenv import load_dotenv
from config import MODEL,SYSTEM_PROMPT



load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def new_history():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        }
    ]

def review_code(code_snippet, conversation_history):
    conversation_history.append({
        "role": "user",
        "content": f"Please review the following code snippet and provide feedback:\n\n{code_snippet}"
    })

    try:
        response = client.chat.completions.create(
            model= MODEL,
            messages=conversation_history,
            temperature= 0.2,
        )
        content = response.choices[0].message.content
        conversation_history.append({
            "role": "assistant",
            "content": content,
        })
        return content
    except Exception as e:
        return f"Error during API call: {e}"
