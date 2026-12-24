import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key : raise ValueError("API kaha hai bhai")

client = Groq(api_key = my_api_key)

model =  "openai/gpt-oss-120b"

role = "user"


from pydantic import BaseModel
class Ticket(BaseModel):
  name :str
  email: str
  issue : str

schema= Ticket.model_json_schema()
response_format = {
    "type" : "json_object"
  }

system_prompt = f"""Extract the personal information from the ticket based on the schema and give me in json format  {schema} """  


message_system = {
  "role" : "system",
  "content" : system_prompt
}
text = "My name is Rudra. My mob no. is 9305959789 . I am from delhi , my email is abc@gmail.com. my issue is i purchase a iphone which is not working"
prompt = f"""  This is a customer ticket . please extract a personal information from this.  {text}"""

message = {
 "role" : role,
  "content" : prompt
}
messages = [message_system , message]
response = client.chat.completions.create(model = model , messages = messages , response_format = response_format , temperature = 0)

answer  = response.choices[0].message.content
# print(answer)



import json 
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

# print(ticket.name)       
# print(ticket.email)
# print(ticket.issue)


print("Name :", ticket.name)
print("Email:", ticket.email)
print("Issue:", ticket.issue)          