# Question 2 
# Why is temperature important in LLM calls?
# Show two code examples demonstrating deterministic vs creative output.


from langchain_ollama import ChatOllama 
from langchain_core.prompts import PromptTemplate

model = ChatOllama(model='llama3')
