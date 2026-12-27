"""Exercise 1 + 1b - Hello, LLM: ask the same question to two models and compare reply, usage, time and cost."""
import json
import os
import time

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()  # reads ANTHROPIC_API_KEY from .env

# ---- settings you can play with ----
RUN = "json"          # "compare" = models + system prompt  |  "json" = structured output (a) and (b)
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

def run_compare():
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


# ---------- structured output ----------
JSON_MODEL = "claude-haiku-5-5"
JSON_TRIES = 3


class MathAnswer(BaseModel):
    answer: str
    confidence: float   # the API enforces "a number"; the 0-1 range is checked in our code below


def run_json():
    print("Question:", QUESTION)

    # (a) ASK for JSON in the system prompt, then parse it ourselves - we only HOPE for the right shape
    print("\n" + "=" * 60)
    print("(a) ASK for JSON - parse with json.loads")
    print("=" * 60)
    ask_rules = (
        "Reply with JSON only, no other text, in this shape: "
        '{"answer": "<short answer>", "confidence": <number from 0 to 1>}'
    )
    for i in range(1, JSON_TRIES + 1):
        response = client.chat.completions.create(
            model=JSON_MODEL,
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "system", "content": ask_rules},
                {"role": "user", "content": QUESTION},
            ],
        )
        raw = response.choices[0].message.content
        try:
            data = json.loads(raw)
            print(f"try {i}: OK   answer={data['answer']!r}  confidence={data['confidence']}")
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"try {i}: FAILED ({type(e).__name__}) - raw reply was:")
            print(raw)

    # (b) ENFORCE the schema with Pydantic - the API must follow it, we get a typed object
    print("\n" + "=" * 60)
    print("(b) ENFORCE with Pydantic - client.chat.completions.parse")
    print("=" * 60)
    for i in range(1, JSON_TRIES + 1):
        response = client.chat.completions.parse(
            model=JSON_MODEL,
            max_tokens=MAX_TOKENS,
            messages=[{"role": "user", "content": QUESTION}],
            response_format=MathAnswer,
        )
        result = response.choices[0].message.parsed
        in_range = 0 <= result.confidence <= 1
        print(f"try {i}: answer={result.answer!r}  confidence={result.confidence}  type={type(result).__name__}")
        if not in_range:
            print("   WARNING: confidence is outside 0-1")


if RUN == "json":
    run_json()
else:
    run_compare()
