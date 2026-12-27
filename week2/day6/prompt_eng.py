import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key :
   raise ValueError("API KEY KAHA HAI BHAI")

client = Groq(api_key = my_api_key)

model = "openai/gpt-oss-120b"

def llm_ans(prompt) :
  message =  {
      "role" : "user",
      "content" : prompt
  }

  messages = [message]

  response = client.chat.completions.create(model = model , messages  = messages)

  ans = response.choices[0].message.content

  return ans 




good_prompt = """

#Role-
you are a support assistent at a mobile/laptop company.

#Task -
you have to classify the isssue in to categories.

#Constraints - 
Classify the issue in to these 3 category - Technical issue , refund Issue , billing isuue.

# Output format - 
Give the issue in one word . the one word should be from the give 3 categories.

# Example -
for instances if user complain my refund is not credit yet then category in refund.

# Fallback 
If the issue is unrelated it is not from the give constrints then return other or sorry i can't resolve this issue.


This is a user complain 

i am not happy with my laptop

Classify this 
"""
print(llm_ans(good_prompt))

bad_prompt = """ This is a user complain 

i am not happy with my laptop

Classify this """

print(llm_ans(bad_prompt))



