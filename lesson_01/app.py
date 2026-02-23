from fastapi import FastAPI
import os
from dotenv import load_dotenv
import uvicorn

# Load .env (if present)
load_dotenv()

app = FastAPI()


@app.get("/")
def read_root():
    return {"status": "ok", "project": "agent-ai-learning"}


def run() -> None:
    """Run the uvicorn server. Exposed as `run-server` script in poetry."""
    host = os.getenv("UVICORN_HOST", "127.0.0.1")
    port = int(os.getenv("UVICORN_PORT", "8000"))
    uvicorn.run("lesson_01.app:app", host=host, port=port, reload=True)


if __name__ == "__main__":
    run()
