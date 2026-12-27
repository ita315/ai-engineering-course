"""Exercise 2 - run a small open-source model locally with Hugging Face transformers.

First run downloads about 1 GB (Qwen2.5-0.5B-Instruct). After that it runs offline, no API key, no bill.
"""
from transformers import pipeline

MODEL = "Qwen/Qwen2.5-0.5B-Instruct"   # tiny on purpose, runs on a laptop CPU
MAX_NEW_TOKENS = 60

# open-ended prompt (English: a 0.5B model is weak in Hebrew)
PROMPT = "Suggest a fun name for a math club for 5th grade girls. Reply with the name only."

generator = pipeline("text-generation", model=MODEL)

# same chat shape as Exercise 1: a list of role/content messages
messages = [{"role": "user", "content": PROMPT}]


def ask(temperature: float) -> str:
    out = generator(
        messages,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=True,
        temperature=temperature,
    )
    # the pipeline returns the whole chat; the last message is the model's reply
    return out[0]["generated_text"][-1]["content"].strip()


print("Prompt:", PROMPT)
for temperature in (0.2, 1.5):
    print("\n" + "=" * 60)
    print(f"temperature = {temperature}")
    print("=" * 60)
    for i in range(1, 4):
        print(f"run {i}: {ask(temperature)}")
