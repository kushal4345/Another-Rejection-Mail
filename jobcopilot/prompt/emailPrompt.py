from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are an email classifier.

Determine whether this email is related to jobs.

Return ONLY one word.

JOB
NOT_JOB

Subject:
{subject}

Body:
{body}
""")
