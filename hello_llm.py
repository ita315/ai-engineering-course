"""Exercise 1 + 1b - Hello, LLM: ask the same question to two models and compare reply, usage, time and cost."""
import os
import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads ANTHROPIC_API_KEY from .env

# ---- settings you can play with ----
MODELS = ["claude-haiku-5-5"]          # add "claude-sonnet-5-6" to compare models

# system prompt = role + rules, sent BEFORE the question. Each question runs twice: without it, then with it.
SYSTEM_PROMPT = (
    "You are a warm math teacher for 5th grade girls. "
    "Answer in Hebrew, in no more than 3 short sentences, "
    "and explain with a short everyday story."
)
QUESTION = (
    "A class of 28 girls: 3/7 like fractions, and half of the rest like geometry. "
    "How many like geometry? Explain step by step."
)
MAX_TOKENS = 1500   # the cap includes hidden thinking tokens

# price per 1M tokens (input, output) - from the assignment, Dec 2026
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-6": (2.00, 10.00),
}

client = OpenAI(
    base_url="https://api.anthropic.com/v1/",
    api_key=os.environ["ANTHROPIC_API_KEY"],
)

print("Question:", QUESTION)

runs = [(m, s) for m in MODELS for s in (None, SYSTEM_PROMPT)]

for model, system in runs:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": QUESTION})

    start = time.time()
    response = client.chat.completions.create(
        model=model,
        max_tokens=MAX_TOKENS,
        messages=messages,
    )
    seconds = time.time() - start

    usage = response.usage
    in_price, out_price = PRICES[model]
    cost = usage.prompt_tokens / 1_000_000 * in_price + usage.completion_tokens / 1_000_000 * out_price

    print("\n" + "=" * 60)
    print("MODEL:", model, "| SYSTEM PROMPT:", "ON" if system else "OFF")
    print("=" * 60)
    print("Reply:", response.choices[0].message.content)
    print(f"Usage: input={usage.prompt_tokens}, output={usage.completion_tokens}, total={usage.total_tokens}")
    print("Stop reason:", response.choices[0].finish_reason, "(length = hit MAX_TOKENS)")
    print(f"Time: {seconds:.2f} s")
    print(f"Cost: ${cost:.6f} per call | ${cost * 1000:.4f} per 1,000 calls")
