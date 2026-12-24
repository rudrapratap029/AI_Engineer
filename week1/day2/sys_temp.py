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
prompt = "suggest me a name for my comapany and give only one name "

message_system = {
  "role": "system",
  "content" : "you are my brand manager of food company  "
} 

message = {
 "role" : role,
  "content" : prompt
}


messages = [ message_system , message]
response = client.chat.completions.create(model = model , messages = messages , temperature= 1.8)

answer  = response.choices[0].message.content
print(answer)