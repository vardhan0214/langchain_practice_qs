# Question 1
# Write a PromptTemplate that converts natural language into structured JSON for:
    #   departure_city
    #   destination_city
    #   travel_date
    #   class_type

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from datetime import date

#  Define Schema 
class TravelInfo(BaseModel):
    departure_city: str = Field(description="City of departure")
    destination_city: str = Field(description="City of arrival")
    travel_date: str = Field(description="Date of travel in YYYY-MM-DD format")
    class_type: str = Field(description="Travel class like Sleeper, 3AC, 2AC")

#   Create Parser
parser = JsonOutputParser(pydantic_object=TravelInfo) 

# Create Model
model = ChatOllama(model='llama3', temperature=0)

# parser = JsonOutputParser()

#  Create Prompt
prompt = ChatPromptTemplate.from_messages([
    # template = 'Give me a imaginary data regarding departure_city, destination_city, travel_date, class_type. \n {format_instructions}',
    # input_variables = [],
    # partial_variables = {'format_instructions': parser.get_format_instructions()}

    ("system", "Extract travel information from the user query."),
    ("human","{query}\n{format_instructions}")
])

#  Sequential Chain (LCEL)
chain = (prompt.partial(format_instructions=parser.get_format_instructions())
        | model 
        | parser
)

response = chain.invoke({
    "query": "I want to travel from Delhi to Mumbai on 25 December in 3AC."
})

print(response)