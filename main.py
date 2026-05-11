<<<<<<< HEAD
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tools_calling_agent,AgentExecutor
load_dotenv()   

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

#llm = ChatOpenAI(model="gpt-4o-mini")
llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")

#mirar si la api esta bien configurada
#response=llm.invoke("¿Cuál es la capital de Francia?")
#print(response)

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text\n{format_instructions}
""",
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query} "),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

agent = create_tools_calling_agent(
    llm=llm, 
    prompt=prompt, 
    tools=[]
    )

agent_executor = AgentExecutor(agent=agent, tools=[], verbose=True)
#raw_response = agent_executor.invoke({"query": "¿Cuál es la capital de Francia?"})
#print(raw_response)
query = input("What can i help you research? ")
raw_response = agent_executor.invoke({"query": query})

try:
    structured_response = parser.parse(raw_response.get("output")[0]["text"])
    print(structured_response)
except Exception as e:
=======
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tools_calling_agent,AgentExecutor
load_dotenv()   

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

#llm = ChatOpenAI(model="gpt-4o-mini")
llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")

#mirar si la api esta bien configurada
#response=llm.invoke("¿Cuál es la capital de Francia?")
#print(response)

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text\n{format_instructions}
""",
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query} "),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

agent = create_tools_calling_agent(
    llm=llm, 
    prompt=prompt, 
    tools=[]
    )

agent_executor = AgentExecutor(agent=agent, tools=[], verbose=True)
#raw_response = agent_executor.invoke({"query": "¿Cuál es la capital de Francia?"})
#print(raw_response)
query = input("What can i help you research? ")
raw_response = agent_executor.invoke({"query": query})

try:
    structured_response = parser.parse(raw_response.get("output")[0]["text"])
    print(structured_response)
except Exception as e:
>>>>>>> 0433e99c4051e3a2b04060d5ceda132956a71a48
    print("Error parsing response", e, "Raw Response - ", raw_response)