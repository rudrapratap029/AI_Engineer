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

  # 3 prompts 

prompt1  = "Hey "
prompt2  = "Write a eassy on machine learning of 1000 words"
prompt3  = "Expalin time travel in detail"
prompts = [prompt1 , prompt2, prompt3]
for prompt in prompts :
  message = {
 "role" : role,
  "content" : prompt
}

  
messages = [message]
response = client.chat.completions.create(model = model , messages = messages , temperature= 1.8  , max_tokens = 5000)

# message_system = { 
#    "role": "system",
#   "content" : "you are my brand manager of food company"
# } 

# message = {
#  "role" : role,
#   "content" : prompt
# }


# messages = [ message_system , message]
# response = client.chat.completions.create(model = model , messages = messages , temperature= 1.8)
usage = response.usage
print(f"Prompt : {prompt} --> your tokens:{usage.prompt_tokens} completion_token : {usage.completion_tokens} total tokens : {usage.total_tokens} Finish Reason : {response.choices[0].finish_reason}")
answer  = response.choices[0].message.content
print(answer)