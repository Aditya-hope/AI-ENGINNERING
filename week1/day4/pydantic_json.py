import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")
client=Groq(api_key=my_api_key)
model= "openai/gpt-oss-120b"
role="user"

#  structure it 
from pydantic import BaseModel
class Complaint(BaseModel):
    name:str
    email:str
    issue:str

schema=Complaint.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f"""extract the personal information from the compalaint strictly based on the schema{schema} and give me in json format and also make the issue concise"""

message_system={
    "role":"system",
    "content":system_prompt
}

text="hello i am aditya .I am from odisha .I have bought an iphone recently but it is not working.my email is aditya1222@gmai.com and number is 1333333"
prompt=f""" This is a customer complaint please extract the personal information from this 
{text}"""
message={
    "role":role,
    "content":prompt
}
messages=[message_system,message]
response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)


answer=response.choices[0].message.content
# print(answer)

# reading the json made
import json
raw_json=answer
data_file=json.loads(raw_json)
complaint=Complaint(**data_file)

print(complaint.name)
print(complaint.email)
print(complaint.issue)