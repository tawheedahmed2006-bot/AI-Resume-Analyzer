
skills = ["Python", "Java", "HTML"]

print("Original skills:", skills)

# Add a skill
skills.append("Machine Learning")
print("After adding:", skills)

# Remove a skill
skills.remove("Java")
print("After removing:", skills)

# Update a skill
skills[0] = "Python Programming"
print("After updating:", skills)

print("Total skills:", len(skills))
