
resume = """
My name is Tawheed Ahmed.
I am a Computer Science student.
My email is tawheed@gmail.com.
My phone number is 9876543210.
I know Python, Java, SQL and HTML.
"""

words = resume.split()
total_words = len(words)

print("RESUME QUALITY REPORT")

print("Total Words:", total_words)

if "@" in resume:
    print("Email: Found")
else:
    print("Email: Not Found")

if "9876543210" in resume:
    print("Phone Number: Found")
else:
    print("Phone Number: Not Found")
