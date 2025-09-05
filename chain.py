from openai import OpenAI
from dotenv import load_dotenv
load_dotenv(override=True)

client = OpenAI()

# Step 1: Outline
outline = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user",
    "content":"Make an outline (3 bullet points) for a short blog post about SQL basics."}]
).choices[0].message.content

print("OUTLINE:\n", outline, "\n")

# Step 2: Expand
expanded = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user","content":f"Expand each point into 2-3 sentences:\n{outline}"}]
).choices[0].message.content
print("EXPANDED SECTIONS:\n", expanded, "\n")

# Step 3: Conclusion
conclusion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user","content":"Write a short conclusion for this blog post on SQL basics."}]
).choices[0].message.content

print("CONCLUSION:\n", conclusion)