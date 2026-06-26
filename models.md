Models-
A unified way to use different models.

Example:

OpenAI
Claude
Gemini
Llama
without changing much of your code.

Prompt Templates
Create dynamic prompts.

Example:

"You are a teacher.
Explain {topic} in simple words."
Output Parsers

Convert messy LLM responses into structured data.

Example:

LLM output:

{
 "name": "Kushal",
 "skill": "Python"
}
Document Loaders

Load data from:

PDFs
Websites
Word files
Databases
Text Splitters

Break large documents into chunks for RAG.

Embeddings

Convert text into vectors.

Example:

"Apple is a fruit"
      ↓
[0.12, 0.94, 0.32, ...]
Vector Stores

Store and search embeddings.

Examples:

FAISS
Pinecone
Chroma
Retrievers

Find relevant information for a query.

Chains

Connect multiple steps.

Example:

User Question
       ↓
Retrieve Documents
       ↓
Create Prompt
       ↓
Call LLM
       ↓
Generate Answer
Agents

Allow LLMs to decide which tools to use.

Example:

Question:
"What's the weather in Delhi and send me a summary?"

Agent:
↓
Use weather API
↓
Analyze data
↓
Generate answer


# Coding Assistant
temperature = 0

# RAG
temperature = 0

# Agent
temperature = 0.1

# General Chatbot
temperature = 0.5

# Creative Writing
temperature = 0.8

# Story Generation
temperature = 1.0