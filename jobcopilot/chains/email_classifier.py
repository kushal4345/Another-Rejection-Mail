from jobcopilot.prompt.emailPrompt import prompt
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

# Find the root project folder (two levels up from jobcopilot/chains/email_classifier.py)
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
dotenv_path = os.path.join(project_root, '.env')

# Load the root .env file specifically
load_dotenv(dotenv_path=dotenv_path)

# Pass the API key explicitly
llm = ChatGroq( 
    model="llama-3.3-70b-versatile",
    temperature=0.1,
    groq_api_key=os.environ.get("GROQ_API_KEY")
)

chain = prompt | llm 


def classify_email(subject, body):
    """
    Invokes the LLM chain to classify the email based on subject and body.
    Returns: 'JOB' or 'NOT_JOB'
    """
    response = chain.invoke({
        "subject": subject,
        "body": body
    })
    return response.content.strip()


if __name__ == "__main__":
    # Test cases
    test_subject = "Software Engineer Job Application - Received"
    test_body = "Thanks for applying to the software engineering role at TechCorp. We will review your application soon."
    
    print("Testing email classifier...")
    result = classify_email(test_subject, test_body)
    print(f"Subject: {test_subject}")
    print(f"Classification result: {result}")
