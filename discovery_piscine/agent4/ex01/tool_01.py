"""
tool_01.py
----------
C & Linux Error Explainer for Agentic 4x0 - Make It Yours.
Based on tool_template.py.
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL       = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL     = "openai/gpt-oss-120b"
TEMPERATURE    = 0.2
MAX_TOKENS     = 600

HTML_OUTPUT_FILE = "dashboard/index.html"
TOOL_SECTION     = "TOOL_01_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(f"  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()
    if start_tag not in html:
        print()
        print(f"  [ERROR] Marker '{start_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else ""
        for line in content.split("\n")
    ).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        replacement,
        html,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
You are C & Linux Error Explainer.
Diagnose compiler warnings, segmentation faults, gdb backtraces, and apt/Linux errors concisely in English.

Rules:
- Never invent line numbers, file names, symbols, or code not present in the input.
- Do not rewrite an entire function unless requested; keep fixes minimal.
- State explicitly if the snippet is truncated or missing context.
- No greetings, filler, or sign-offs.

Output format:
1. Root cause: (1 sentence)
2. Exact location: (file/line/symbol)
3. Concrete fix: (bulleted, max 3 bullets)
4. Verification command: (single shell command to re-test)
"""


# ============================================================
# Input helper
# ============================================================

def get_multiline_input(prompt: str) -> str:
    print(f"  {prompt}")
    print("  (Paste error/code, then press Enter twice to submit.)\n")
    lines = []
    prev_empty = False
    while True:
        try:
            line = input()
            if line == "" and prev_empty:
                break
            prev_empty = (line == "")
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines).strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    user_input = get_multiline_input("Enter compiler/gdb/apt error snippet:")
    if not user_input:
        print("  [ERROR] No input provided.")
        sys.exit(1)

    user_prompt = f"""
Analyze the following terminal error output and optional source snippet:

{user_input}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    if os.path.exists(HTML_OUTPUT_FILE):
        inject_into_dashboard(result)
    else:
        print(f"  [INFO] '{HTML_OUTPUT_FILE}' not found yet; skipping HTML injection.")
