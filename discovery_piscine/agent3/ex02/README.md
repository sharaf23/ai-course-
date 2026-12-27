## First Email in Code

### Objective
The goal was to generate a personalized outreach email using client information from an external `clients.txt` file.

### Client 1 – MediCare Solutions

The script reads the client profile and inserts it into the user prompt using the `{client_profile}` placeholder.

The generated email addressed Sophie Nguyen and referenced several details from the profile:
- MediCare Solutions operates in the healthcare industry.
- The company has 120 employees.
- It uses Excel and paper-based patient records.
- It has no centralized patient data system.
- It is looking for a solution before the Q3 audit.

### What I learned
I learned how to read external text files in Python, use their content inside a prompt template, and send that information to an AI model to generate a personalized email.

I also noticed that the model can invent product features when the prompt does not explicitly restrict it from doing so. This showed me why clear instructions and factual accuracy are important.
