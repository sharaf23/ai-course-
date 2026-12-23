# Agentic 1x0 — Exercise 02

## USER_PROMPT_TEMPLATE vs USER_PROMPT

In the previous project, `article.py` used a `USER_PROMPT` to send a specific request to the AI, while this project uses `USER_PROMPT_TEMPLATE` with a `{candidate_profile}` placeholder that is automatically replaced with the actual candidate's information.

This makes it possible to process multiple candidate profiles using the same prompt structure, ensuring consistent and predictable results without writing a new prompt for each candidate.
