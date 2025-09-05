import os
from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")

def multiplication(x, y):
    result = x * y
    print(result)

def add(x, y):
    result = x + y
    print(result)

def subtraction(x, y):
    result = x - y
    print(result)

def devide(x, y):
    result = x / y
    print(result)

system_prompt = "You are a calculater router.\n"
system_prompt += "Your responsibility is to take the user prompt and decide his intent.\n"
#system_prompt += "You have 4 routes. [*,+,-,/]\n"
system_prompt += "You have 4 routes. [multiplication,add,subtraction,devide]\n"
system_prompt += "You extract two numbers. [x,y]\n"
system_prompt += "For example. User Prompt: add 2 to 3. route = add, x = 2, y = 3\n"
system_prompt += "For example. User Prompt: 3 * 5. route = multiplication, x = 3, y = 5\n"
system_prompt += "Output JSON: {\"route\":\"add\", \"x\":x, \"y\":y}"

model = "gpt-4o-mini"



def router(request):
    client = OpenAI()
    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "system", "content": system_prompt},
            {"role": "user", "content":request}],
    response_format={"type": "json_object"}
    )

    answer = response.choices[0].message.content
    answer = json.loads(answer)
    route = answer["route"]
    x = int(answer["x"])
    y = int(answer["y"])

    print(answer)

    globals()[route](x,y)   

router("7 * 5")