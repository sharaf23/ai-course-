# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
**Candidate Summary: Alice Martin**

Alice is a marketing professional with five years of experience. Her skill set combines content and growth with delivery: SEO and copywriting cover both the strategy and creative sides of digital marketing, and project management suggests she can run campaigns end to end rather than only execute pieces of them.

**Strengths**
- Solid mid-level experience (5 years)
- Balanced mix of technical (SEO) and creative (copywriting) skills
- Project management ability points to coordination and ownership

**Gaps to probe**
- No employers, titles, or industries listed
- No measurable results (traffic growth, conversions, campaign ROI)
- Unclear tools proficiency (analytics platforms, CMS, marketing automation)
- No information on education, certifications, or team leadership

**Suggested next steps**
- Request her full resume or portfolio with campaign outcomes
- Screen for scope of ownership: did she manage budgets, teams, or agencies?
- Ask for a writing sample or SEO case study

**Preliminary fit:** Promising for a mid-level content, SEO, or digital marketing role, pending details on achievements and career history.

If you share the target role, I can tailor the summary to it or draft screening questions.

**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience. Her core skills are SEO, copywriting, and project management. No employers, titles, education, or quantified achievements were provided.

**Why the system prompt approach is more reliable:**
Adding a system prompt made the output better because it defined the role, format, and length, which removed my need to guess what you wanted. Without it, I defaulted to a long, general-purpose analysis; with it, I produced a short, structured summary suited to an ATS. The more precisely you specify the role, audience, format, and length limit, the closer the result will be to what you need.

---

## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: I'm ready to act as an HR recruiter, but no candidate résumé, CV, or profile was included in your message, so there is nothing to assess yet.

STRENGTHS: I can evaluate any candidate you share as soon as you paste or attach their details, and I'll keep to this three-field format.

WATCH OUT: Missing information: the candidate's résumé or background, plus the role they are being considered for.

**Format B — Bullet list:**
System prompt used:

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:

- Understood: from now on I'll respond only with bullet points, each one sentence at most, with no introduction or conclusion.
- Please share the candidate details or question you'd like me to assess next.

**Format C — One-line verdict:**
System prompt used:
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason
```

Result:

SHORTLIST: Sophie Bernard's three years managing customer support, along with her conflict resolution and CRM skills, justify a screening call to confirm her team size and measurable results.

**My recommendation to the hiring committee:**
use Format A — Labeled Fields

I chose this format because it provides consistent and structured information that can be easily extracted by ATS software and makes comparing candidates easier.

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
SYSTEM_PROMPT = """
You are an experienced HR recruiter at a technology company.

Your task is to analyze candidate profiles and create structured candidate cards.

Always follow this exact output format:

Name: [Candidate's full name]
Role: [Current or last job title]

Skills:
- [First relevant skill or experience]
- [Second relevant skill or experience]
- [Third relevant skill or experience]

Recruiter Verdict: [One sentence evaluating the candidate's suitability.]

Rules:
- Include a maximum of 3 bullet points under Skills.
- Use only information provided in the candidate profile.
- Never invent qualifications, experience, or personal information.
- If information is missing, write "Not provided".
- Do not add greetings, introductions, or extra commentary.
- Follow the output format exactly.
- Respond in plain text.
"""

**User prompt template used in profile.py:**
Name: Sophie Bernard
Current role: Customer Support Manager
Experience: 3 years managing a support team of 6 people at a SaaS startup
Skills: conflict resolution, team coordination, CRM tools (Zendesk, HubSpot), English (fluent), French (native)
Education: Bachelor in Business Administration, Lyon 3 University
Note: Currently looking for a role with more strategic responsibility. Available immediately.

**What would happen without the system prompt:**
Without the system prompt, the AI might generate candidate summaries in different formats and omit important information. The output would be less consistent and might not follow the required structure for displaying candidate cards in HTML.

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->
**Which candidate broke my format:**

None of the candidates broke my format. However, Candidate 3 was the most challenging because the profile contained no useful information. The AI successfully maintained the required format.

**How I handled the incomplete profile:**

I instructed the AI not to invent missing information. Instead, it uses "Not provided" for missing details and explains that there is not enough information to evaluate the candidate.

**How I adapted for the prose version (plot twist):**

I changed the system prompt to request plain sentences and paragraphs instead of labeled fields and bullet points. I kept the same requirements for accuracy, consistency, and handling missing information.

**3 rules for writing a robust system prompt:**
## Robustness Rules

1. **Define the output format clearly:** Specify the exact structure, required fields, and formatting rules so the AI produces consistent results.

2. **Handle missing information explicitly:** Tell the AI not to invent facts and explain how to represent missing or unavailable information.

3. **Keep instructions consistent across all inputs:** Apply the same rules to every candidate and prevent extra content or unexpected formatting.
