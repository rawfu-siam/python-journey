'''
You have a list of email addresses collected from a website sign-up form. 
Because users typed them in carelessly, some emails have extra spaces, weird 
capitalization, or aren't valid emails at all (missing an @ symbol).
Write a Python program that cleans the list and separates the valid emails from 
the invalid ones.


✅ Expected Output - 
Valid Emails: ['alice@example.com', 'bob.smith@gmail.com', 'diana@company.org', 'evan.taylor@outlook.com']
Invalid Emails: ['charlie_yahoo.com', 'invalid-email-address']
'''

raw_emails = [
    "  Alice@Example.com ",
    "bob.smith@gmail.com",
    "charlie_yahoo.com",
    "  DIANA@COMPANY.ORG  ",
    "invalid-email-address",
    "Evan.Taylor@Outlook.com "
]

valid_emails = []

invalid_emails = []

for email in raw_emails:
    cleaned_email = email.strip().lower()

    if "@" in cleaned_email:
        valid_emails.append(cleaned_email)
    else:
        invalid_emails.append(cleaned_email)

print("Valid Emails:", valid_emails)
print("Invalid Emails:", invalid_emails)
