import os 
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq( 
    model="llama-3.3-70b-versatile",
    temperature=0.7
)

role = input("Enter your role : ")
subject = input("Enter your subject : ")

prompt = """you are a teacher of role{role} and subject {subject} 
that give the ans of each and every query of the user
"""






