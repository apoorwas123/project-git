from information_extractor import (
    extract_information
)


sample_resume = """

Apoorwa Sahu

Email: apoorwa@example.com

Phone: +91 9876543210

Education:
B.Tech Computer Science and Data Science
BBD Institute of Technology

Technical Skills:
Python, SQL, Power BI, Excel,
Pandas, NumPy, Machine Learning,
NLP, TensorFlow, Git, GitHub

Experience:
Data Analyst Intern
Worked with Python and SQL.

Projects:
AI Resume Screening System using
Python, NLP and Machine Learning.

Certifications:
Python Essentials
Cisco Networking Academy
Data Science Certification
Udemy

"""


result = extract_information(
    sample_resume
)


print("\n")
print("=" * 70)
print("IMPROVED RESUME INFORMATION EXTRACTION")
print("=" * 70)


print("\nName:")
print(result["name"])


print("\nEmail:")
print(result["email"])


print("\nPhone:")
print(result["phone"])


print("\nSkills:")

for skill in result["skills"]:

    print("✓", skill)


print("\nEducation:")

for item in result["education"]:

    print("✓", item)


print("\nExperience:")

for item in result["experience"]:

    print("✓", item)


print("\nProjects:")

for item in result["projects"]:

    print("✓", item)


print("\nCertifications:")

for item in result["certifications"]:

    print("✓", item)