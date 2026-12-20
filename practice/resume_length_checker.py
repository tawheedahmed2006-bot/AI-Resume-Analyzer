
resume = """
My name is Tawheed Ahmed.
I am a Computer Science student.
I have knowledge of Python, Java, SQL and HTML.
I have learned Machine Learning.
"""

words = resume.split()
total_words = len(words)

print("Total Resume Words:", total_words)

if total_words < 50:
    print("Resume is too short.")
else:
    print("Resume length is good.")
