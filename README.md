Fun Fact Generator Agent

A LangChain-powered AI agent that generates interesting fun facts about three user-provided items.

The system uses:

Google Gemini as the language model

Tavily Search for retrieving information from the web

LangChain Agents to combine reasoning and tool usage

Runnable pipelines for modular AI workflows

When the user enters three things, the agent returns a separate fun fact for each one.

Project Overview

This project demonstrates how to build an AI agent that can use external tools to enhance its responses.

The workflow:

User provides three items.

The input is formatted using a prompt template.

A LangChain agent processes the request.

The agent can call the Tavily search tool if needed.

The LLM generates fun facts.

The output is parsed and returned to the user.

Technologies Used

Python

LangChain

Google Gemini

Tavily Search

Pydantic

python-dotenv

uv

Project Structure
fun-fact-agent
│
├── main.py
├── pyproject.toml
├── .env
└── README.md
Installation

This project uses uv, a fast Python package manager and environment manager.

1. Install uv

Install uv if you do not already have it:

pip install uv

Or using the official installer:

curl -Ls https://astral.sh/uv/install.sh | sh
Clone the Repository
git clone https://github.com/RandyBlessingOseiNartey/langchain_funfact_generator.git
cd fun-fact-agent
Create a Virtual Environment
uv venv

Activate the environment.

Windows
.venv\Scripts\activate
Mac / Linux
source .venv/bin/activate
Install Dependencies

If the project uses pyproject.toml, install dependencies with:

uv sync

Or add packages manually:

uv add langchain langchain-core langchain-google-genai langchain-tavily python-dotenv pydantic
Environment Variables

Create a .env file in the project root.

GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key

These keys are required for:

Google Gemini API

Tavily Search API

How the Application Works
Load Environment Variables

The application loads API keys using dotenv.

load_dotenv()
Initialize the Language Model

The system uses Gemini 2.5 Flash Lite.

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=1.0
)
Tavily Search Tool

The agent is equipped with a search tool.

tool = TavilySearch(
    max_results=5,
    topic="general"
)

This allows the agent to retrieve real-time information from the web.

Creating the Agent

The LangChain agent combines the LLM and tools.

agent = create_agent(model=llm, tools=[tool])

The agent can decide when to:

generate responses

perform web searches

Prompt Template

The prompt defines the behavior of the system.

prompt = ChatPromptTemplate.from_messages([
("system","you are a fun fact teller. the user will enter three things. Your job is to return a fun fact for each of them separately"),
("human","{inputs}")
])
Structured Output Schema

A schema is defined using Pydantic to enforce structured outputs.

class llm_schema(BaseModel):
    first_funfact: list[str]
    second_funfact: list[str]
    third_funfact: list[str]
Runnable Pipeline

LangChain allows chaining components together.

sequence = (
    dict_maker_runnable
    | prompt
    | agent
    | custom_parser_runnable
    | StrOutputParser()
)

Each component processes the output of the previous step.

Running the Application

Run the script:

python main.py

You will see the prompt:

Name three things to get their fun fact:

Example input:

Mars, Tiger, Pizza

Example output:

Mars: Mars has the tallest volcano in the solar system, Olympus Mons.

Tiger: A tiger's roar can be heard up to 3 kilometers away.

Pizza: The world's largest pizza measured over 13,000 square feet.
Example Workflow

User enters three items.

Input is converted to a dictionary.

Prompt template formats the request.

Agent processes the prompt.

Tavily search may be used if needed.

LLM generates fun facts.

Output parser extracts the final response.

Possible Improvements

Future enhancements could include:

Streaming responses

Web interface using FastAPI or Streamlit

Memory for conversation history

Better structured output enforcement

Deployment as an API service

Learning Goals

This project demonstrates:

Building AI agents with LangChain

Integrating external tools with LLMs

Creating Runnable pipelines

Using structured outputs with Pydantic

Managing Python environments with uv

License

This project is open-source and available under the MIT License.