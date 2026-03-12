from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser






load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=1.0)

inputs = input("Name three things to get their fun fact: ")




tool = TavilySearch(
    max_results=5,
    topic="general",
    # include_answer=False,
    # include_raw_content=False,
    # include_images=False,
    # include_image_descriptions=False,
    # include_favicon=False,
    # search_depth="basic",
    # time_range="day",
    # include_domains=None,
    # exclude_domains=None,
    # country=None
)



#AGENT
agent=create_agent(model=llm, tools=[tool])




def dict_maker(inputs:str)->dict:
    return {"inputs": inputs}
dict_maker_runnable=RunnableLambda(dict_maker)

prompt = ChatPromptTemplate.from_messages([
    ("system", "you are a fun fact teller. the user will enter three things. Your job is to return a fun fact for each of them separately "),
    ("human", " {inputs}")
])

class llm_schema(BaseModel):
    first_funfact: list[str] = Field(description="first fun fact")
    second_funfact: list[str] = Field(description="second fun fact")
    third_funfact: list[str] = Field(description="third fun fact")

structured_llm=llm.with_structured_output(llm_schema)















def custom_parser(message:dict):
    return message["messages"][-1]
    
    
custom_parser_runnable=RunnableLambda(custom_parser)

sequence=dict_maker_runnable | prompt | agent | custom_parser_runnable | StrOutputParser() |
response=sequence.invoke(inputs)
print(response)