import os 
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key :  raise ValueError("API kaha hai bhai")

client = Groq(api_key = my_api_key)

model =  "openai/gpt-oss-120b"

role = "user"

from pydantic import BaseModel

class Description(BaseModel) : 
 required_skill : str
 prefered_skill : str
 communicating_language : str
 expierence : int
 location :str
 key_responsibilities : str


Schema = Description.model_json_schema()
response_format = {
 "type" : "json_object"
}

system_prompt = f""" Extract the required skills from the job description based on the given schema and give me in json format. {Schema} """

message_system = {
 "role" : "system",
 "content" : system_prompt
}

text = """ 
Software Developer – Job Description (Company Side)

Job Title: Software Developer (Full Stack / Backend)

Job Description:

We are looking for a passionate and motivated Software Developer to join our engineering team. The ideal candidate should have a strong understanding of software development principles and experience with modern web technologies. You will be responsible for designing, developing, testing, and maintaining scalable web applications while collaborating with cross-functional teams to deliver high-quality software solutions.

Key Responsibilities:

Design, develop, and maintain web applications and RESTful APIs.
Build scalable backend services using Node.js and Express.js.
Develop responsive user interfaces using React.js.
Design and manage MongoDB databases.
Implement authentication, authorization, and application security.
Write clean, efficient, and well-documented code.
Debug, test, and optimize applications for performance.
Collaborate with product managers, designers, and other developers.
Participate in code reviews and follow software development best practices.
Use Git for version control and contribute to Agile development processes.
Required Skills:

Proficiency in JavaScript, Node.js, Express.js, React.js, and MongoDB.
Good understanding of HTML, CSS, and REST APIs.
Knowledge of Git and GitHub.
Basic understanding of Data Structures and Algorithms.
Strong analytical and problem-solving skills.
Good communication and teamwork abilities.
Preferred Qualifications:

Bachelor's degree in Computer Science, Information Technology, or a related field.
Experience with cloud platforms, Docker, or CI/CD is a plus.
Knowledge of AI/ML or Generative AI is an added advantage.
Location: As per company requirement (On-site/Hybrid/Remote)

Employment Type: Full-Time

Experience: 0–2 Years (Freshers are encouraged to apply)

"""

prompt = f""" This is a job description , please extract required skill from this {text}  """

message = {
 "role" : role,
 "content" : prompt
}

messages = [message_system , message]

response = client.chat.completions.create(model = model , messages = messages , response_format = response_format , temperature = 0)

answer  = response.choices[0].message.content

import json 
raw_json = answer
data_file = json.loads(raw_json)
description = Description(**data_file)

print("Required Skill :", description.required_skill)
print("Prefered Skill:", description.prefered_skill)
print("Communicating language:", description.communicating_language)
print("Expierence:", description.expierence)
print("Location:", description.location)
print("Key Responisibilities:", description.key_responsibilities)

# print("\n========== Job Description ==========\n")

# print("Required Skills:")
# print(description.required_skill)

# print("\nPreferred Skills:")
# print(description.prefered_skill)

# print("\nCommunication Language:")
# print(description.communicating_language)

# print("\nExperience:")
# print(description.expierence)

# print("\nLocation:")
# print(description.location)

# print("\nKey Responsibilities:")
# print(description.key_responsibilities)