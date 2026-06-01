from agents.email_agent import analyze_email

email = """
Hi Ajith,

We reviewed your application and would like to schedule an interview
on Friday at 10 AM.

Please let us know if you are available.

Regards,
HR Team
"""

result = analyze_email(email)

print("\n=== AI EMAIL ANALYSIS ===\n")
print(result)