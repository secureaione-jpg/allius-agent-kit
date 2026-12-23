"""Redact a prompt, ask a model, restore the answer. pip install requests openai"""
import os

import requests
from openai import OpenAI

API = "https://allius.app/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['ALLIUS_API_KEY']}"}

prompt = "Write a short apology to Sara Whitfield (sara@example.com) for the late refund."

redacted = requests.post(f"{API}/redact", json={"text": prompt}, headers=HEADERS, timeout=30).json()
print("Model sees:", redacted["text"])

answer = OpenAI().chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": redacted["text"]}],
).choices[0].message.content

restored = requests.post(
    f"{API}/restore", json={"text": answer, "map": redacted["map"]}, headers=HEADERS, timeout=30
).json()
print(restored["text"])
