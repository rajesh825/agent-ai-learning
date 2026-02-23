from dotenv import load_dotenv
import os
from openai import OpenAI
from typing import Any, Dict, List, Optional


def get_openai_api_key() -> Optional[str]:
    return os.getenv("OPENAI_API_KEY")


def make_client() -> OpenAI:
    return OpenAI()


def ask_question(client: OpenAI, messages: List[Dict[str, Any]]) -> str:
    resp = client.responses.create(model="gpt-4.1", input=messages)
    # return the text of the first output chunk
    return resp.output[0].content[0].text


def main(messages: Optional[List[Dict[str, Any]]] = None) -> Optional[str]:
    """Main entrypoint for running a quick compare check. Returns response text or None.

    The function is safe to import (it does not run on import) and is testable by
    injecting a fake `OpenAI` client.
    """
    # Load environment from .env but do not override existing environment variables
    load_dotenv(override=False)
    key = get_openai_api_key()
    if not key:
        print("OpenAI API Key not set - please set OPENAI_API_KEY in your environment")
        return None

    client = make_client()
    if messages is None:
        messages = [{"role": "user", "content": "What is 2+2?"}]

    text = ask_question(client, messages)
    print(text)
    return text


if __name__ == "__main__":
    main()
