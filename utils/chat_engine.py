# utils/chat_engine.py

from ollama import chat
from config import MODEL_NAME


def get_response(messages):
    response = chat(model=MODEL_NAME, messages=messages)
    return response["message"]["content"]


def get_response_stream(messages):
    """Stream responses from Ollama."""
    stream = chat(model=MODEL_NAME, messages=messages, stream=True)
    for chunk in stream:
        yield chunk["message"]["content"]
