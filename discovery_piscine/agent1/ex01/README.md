## Format Tests

Format A — Labeled Fields:
input:
system:You are an HR recruiter. Always respond using these exact fields:

PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]

Never add anything outside these three fields.
user:
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration


output:PROFILE: Sophie Bernard is a business administration graduate with 3 years of experience as a customer support manager, skilled in conflict resolution and CRM tools, and fluent in English.

STRENGTHS: Her hands-on management experience combined with conflict resolution skills and CRM proficiency makes her a strong fit for customer-facing or service leadership roles.

WATCH OUT: No target role or measurable results (team size, satisfaction scores, retention figures) were provided, so her management scope and impact can't yet be verified.


Format B — Bullet List
input:
system:You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]

Never add anything outside these three fields.
user:
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration

output:- Sophie Bernard is a business administration graduate with 3 years of experience as a customer support manager.
- Her conflict resolution skills and CRM proficiency make her a solid fit for customer service leadership roles.
- She is fluent in English, which supports client-facing and international support work.
- Her team size, performance metrics, and target role are not stated, so the scope of her management experience is unverified.

Format C — One-line Verdict

input:
system:```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason
```

PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]

Never add anything outside these three fields.
user:
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
output:
SHORTLIST: Sophie Bernard's three years managing customer support, along with her conflict resolution and CRM skills, justify a screening call to confirm her team size and measurable results.
