"""One place that says which model we talk to, and how long we wait. Any OpenAI-compatible server works:
  the lab's scripted stand-in (default):   MODEL_URL=http://localhost:8800/v1   MODEL=lab-mimic
  Ollama on your machine:                  MODEL_URL=http://localhost:11434/v1  MODEL=<a model you pulled, e.g. a small instruct model>
  llama.cpp's llama-server / LM Studio:    their /v1 address, and the model name they show"""
import os
from openai import OpenAI
opts = {"timeout": float(os.environ.get("MODEL_TIMEOUT", "30"))}                      # seconds per attempt
if "MODEL_RETRIES" in os.environ: opts["max_retries"] = int(os.environ["MODEL_RETRIES"])   # the client's default is 2 retries
client = OpenAI(base_url=os.environ.get("MODEL_URL", "http://localhost:8800/v1"), api_key=os.environ.get("MODEL_API_KEY", "not-needed-locally"), **opts)
MODEL = os.environ.get("MODEL", "lab-mimic")
def ask(messages, **kw):
    return client.chat.completions.create(model=MODEL, messages=messages, temperature=0, **kw)
