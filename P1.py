import re
text = "My phone number is 9876543210 and my email is test@gmail.com"
phone = re.search(r'\d{10}', text)
email = re.search(r'\S+@\S+', text)
print("Phone Number:", phone.group())
print("Email:", email.group())
