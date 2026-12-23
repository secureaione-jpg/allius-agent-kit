"""Every request protected by changing one line. pip install openai

The key is your Allius key, a colon, then your own OpenAI key. Allius swaps
personal details for stand-ins on the way out and puts them back in the reply.
Your OpenAI key is used for the call and never stored.
"""
import os

from openai import OpenAI

client = OpenAI(
    api_key=f"{os.environ['ALLIUS_API_KEY']}:{os.environ['OPENAI_API_KEY']}",
    base_url="https://allius.app/v1/proxy",
)

reply = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Draft a reply to Sara Whitfield on 07700 900123."}],
)
print(reply.choices[0].message.content)  # Sara's real name and number, back in place
