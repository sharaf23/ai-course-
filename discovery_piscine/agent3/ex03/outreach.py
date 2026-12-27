"""
outreach.py
-----------
Agentic 3x0 - Feed the Machine

This version processes every client profile and generates two emails
for each client:
1. Original version (uses the original system prompt).
2. Updated version (treats client information as potentially outdated).

Usage:
    python3 outreach.py
"""

import html as html_lib
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.4
MAX_TOKENS = 350

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "index.html")
CLIENTS_FILE = os.path.join(SCRIPT_DIR, "clients.txt")

ORIGINAL_EMAILS_PLACEHOLDER = "<!-- ORIGINAL_EMAILS -->"
UPDATED_EMAILS_PLACEHOLDER = "<!-- UPDATED_EMAILS -->"


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <section class="email-section">
            <h2>Original Emails</h2>
            <div class="emails-list">
                <!-- ORIGINAL_EMAILS -->
            </div>
        </section>

        <section class="email-section">
            <h2>Updated Emails — Handling Data Uncertainty</h2>
            <div class="emails-list">
                <!-- UPDATED_EMAILS -->
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    parent_dir = os.path.dirname(SCRIPT_DIR)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = next((path for path in candidates if os.path.exists(path)), None)

    if filepath is None:
        print("\n  [ERROR] .env file not found.")
        print("  Create .env in the exercise folder or its parent folder.")
        print("  Add: GROQ_API_KEY=your_key_here\n")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(
                    f"  [WARNING] .env line {line_number} is not valid. Skipping."
                )
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print("\n  [ERROR] GROQ_API_KEY is missing or still a placeholder.")
        print("  Open .env and add your real key.")
        print("  Get a key at: https://console.groq.com\n")
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send prompts to Groq and return the generated email text."""
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print("\n  Sending your prompt to the AI...")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as error:
        status = error.code
        body = error.read().decode("utf-8", errors="replace")
        if status == 401:
            print("\n  [ERROR] Authentication failed (HTTP 401). Check your API key.\n")
        elif status == 429:
            print("\n  [ERROR] Rate limit reached (HTTP 429). Try again later.\n")
        else:
            print(f"\n  [ERROR] Groq returned HTTP {status}.")
            print(f"  Details: {body}\n")
        sys.exit(1)
    except (OSError, json.JSONDecodeError, KeyError, IndexError, TypeError) as error:
        print(f"\n  [ERROR] Could not read a valid response from Groq: {error}\n")
        sys.exit(1)

    print("  Response received.")
    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """Read profiles separated by a line containing only '---'."""
    if not os.path.exists(filepath):
        print(f"\n  [ERROR] '{filepath}' not found.")
        print("  Make sure clients.txt is in the same folder as outreach.py.\n")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as file:
        content = file.read()

    raw_chunks = re.split(r"^---$", content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [
            line for line in chunk.splitlines()
            if not line.strip().startswith("#")
        ]
        clean_profile = "\n".join(clean_lines).strip()
        if clean_profile:
            clients.append(clean_profile)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def format_emails(emails: list) -> str:
    """Turn a list of generated emails into HTML cards."""
    email_cards = []

    for client_number, email_content in enumerate(emails, start=1):
        formatted_lines = []
        for line in email_content.splitlines():
            clean_line = line.strip()
            if clean_line:
                safe_line = html_lib.escape(clean_line)
                safe_line = re.sub(
                    r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe_line
                )
                formatted_lines.append(f"            <p>{safe_line}</p>")
            else:
                formatted_lines.append("            <br>")

        card = (
            '        <div class="email-card">\n'
            f'            <div class="email-number">Client {client_number}</div>\n'
            + "\n".join(formatted_lines)
            + "\n        </div>"
        )
        email_cards.append(card)

    return "\n\n".join(email_cards)


def generate_html(original_emails: list, updated_emails: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """Generate one page containing the original and updated email sets."""
    if len(original_emails) != len(updated_emails):
        raise ValueError("Original and updated email lists must have the same length.")

    html_page = HTML_TEMPLATE.replace(
        ORIGINAL_EMAILS_PLACEHOLDER, format_emails(original_emails)
    )
    html_page = html_page.replace(
        UPDATED_EMAILS_PLACEHOLDER, format_emails(updated_emails)
    )

    with open(html_file, "w", encoding="utf-8") as file:
        file.write(html_page)

    print(
        f"\n  {len(original_emails)} original and {len(updated_emails)} updated "
        f"email(s) written to '{html_file}'."
    )
    print("  Open index.html in your browser to compare both versions.\n")


# ============================================================
# Prompts
# ============================================================

SYSTEM_PROMPT = """- You do not know what product or service the sender offers.
- Never describe product features, benefits, capabilities, or solutions.
- Never use claims such as "our platform can..." or "our solution provides...".
- Do not assume that the sender's company has a specific product.
- Instead, invite the prospect to discuss their needs.
- Never turn an unknown detail into a fact.""" 

UPDATED_SYSTEM_PROMPT = SYSTEM_PROMPT + """

- Refer to client information as something you have on record,
  not as guaranteed current information.
- Use natural phrases such as "I have a note that..." or
  "If this is still the case...".
- Ask whether the mentioned situation is still accurate.
- Never present potentially outdated information as a confirmed
  current fact.
- Do not invent product capabilities.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write one concise, personalized outreach email using the profile.
Do not include analysis or explain your process. Return only the email.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    original_emails = []
    updated_emails = []

    for client_number, client_profile in enumerate(clients, start=1):
        print(f"\n  Processing client {client_number}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(
            client_profile=client_profile
        )

        print("  Generating original email...")
        original_email = call_ai(SYSTEM_PROMPT, user_prompt)
        original_emails.append(original_email)

        print("  Generating updated email with data uncertainty...")
        updated_email = call_ai(UPDATED_SYSTEM_PROMPT, user_prompt)
        updated_emails.append(updated_email)

    generate_html(original_emails, updated_emails)
