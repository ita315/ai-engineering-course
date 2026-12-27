"""Exercise 1c - answer questions ONLY from a file, quote the source, refuse when it isn't there.

Usage:
    python file_qa.py data/grade5_fractions.txt "your question"
    python file_qa.py data/grade5_fractions.txt          (asks for the question)
"""
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

MODEL = "claude-haiku-5-5"
MAX_TOKENS = 1500
NOT_FOUND = "I can't find that in the document."

SYSTEM_PROMPT = f"""You answer questions about a document.
Rules:
1. Answer ONLY from the document. No outside knowledge, no guessing.
2. Copy the exact passage from the document that supports the answer into "quote", word for word.
3. If the answer is not in the document, set found=false, quote="" and answer exactly: {NOT_FOUND}
4. Answer in the language of the question."""


class FileAnswer(BaseModel):
    answer: str
    quote: str
    found: bool


def normalize(text: str) -> str:
    """Collapse all whitespace so a line break doesn't fail the quote check."""
    return " ".join(text.split())


# 1. load the file
if len(sys.argv) < 2:
    sys.exit("Usage: python file_qa.py <file> [question]")
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    document = f.read()

# 2. get the question
question = sys.argv[2] if len(sys.argv) > 2 else input("Question: ")

# 3. build the context: rules (system) -> document between markers -> question LAST
user_message = (
    "--- DOCUMENT START ---\n"
    f"{document}\n"
    "--- DOCUMENT END ---\n\n"
    f"Question: {question}"
)

client = OpenAI(
    base_url="https://api.anthropic.com/v1/",
    api_key=os.environ["ANTHROPIC_API_KEY"],
)

response = client.chat.completions.parse(
    model=MODEL,
    max_tokens=MAX_TOKENS,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ],
    response_format=FileAnswer,
)
result = response.choices[0].message.parsed

# 4. check the quote in code - don't trust the model
if result.found:
    if not result.quote.strip():
        check = "WARNING: found=true but the quote is empty"
    elif normalize(result.quote) in normalize(document):
        check = "OK - the quote really appears in the document"
    else:
        check = "WARNING: the quote does NOT appear in the document (made up or changed)"
else:
    check = "not found - nothing to check"

# 5. print
print("Question:", question)
print("Found:   ", result.found)
print("Answer:  ", result.answer)
print("Quote:   ", result.quote or "-")
print("Check:   ", check)
u = response.usage
print(f"Usage:    input={u.prompt_tokens}, output={u.completion_tokens}, total={u.total_tokens}")
