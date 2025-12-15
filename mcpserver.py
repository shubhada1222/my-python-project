import os
import requests
from fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

mcp = FastMCP("GroqServer")


@mcp.tool
def ask_groq(prompt: str) -> str:
    """Send a prompt to Groq LLM and return the reply."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "Error: GROQ_API_KEY is not set in .env"

    try:
        resp = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt},
                ],
            },
            timeout=60,
        )

        if resp.status_code != 200:
            try:
                err = resp.json()
            except Exception:
                err = resp.text
            return f"Groq API error {resp.status_code}: {err}"

        data = resp.json()
        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error talking to Groq API: {e}"


if __name__ == "__main__":
    mcp.run()
