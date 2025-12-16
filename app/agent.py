import json
from strands import Agent
from strands.models.ollama import OllamaModel
from app.prompt import KTP_PROMPT

model = OllamaModel(
    host="http://localhost:11434",
    model_id="gemma3",
    temperature=0.0
)

agent = Agent(model=model)

def extract_ktp(ocr_text: str) -> dict:
    prompt = KTP_PROMPT.format(ocr_text=ocr_text)
    response = agent(prompt)
    return response

