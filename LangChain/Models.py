import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq( 
    model="llama-3.3-70b-versatile",
    temperature=1.8
    
)

response = llm.invoke("what is java")

full_response = ""

# for chunk in response:
#     full_response += chunk.content
#     print(chunk.content, end="")

print("\n")
print(response.content)