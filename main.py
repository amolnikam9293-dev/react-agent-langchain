from typing import List, Union
from dotenv import load_dotenv

load_dotenv()

from langchain_core.tools import render_text_description, tool, Tool
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_classic.agents.output_parsers import ReActSingleInputOutputParser
from langchain_classic.schema import AgentAction, AgentFinish
from langchain_classic.agents.format_scratchpad.log import format_log_to_str

from callbacks import AgentCallbackHandler

@tool
def get_text_length(text: str) -> int:
    """Returns the length of a text by characters"""
    print(f"get_text_length enter with {text=}")
    text = text.strip("'\n").strip(
        '"'
    )
    return len(text)

def find_tool_by_name(tools: List[Tool], tool_name: str) -> Tool:
    for tool in tools:
        if tool.name == tool_name:
            return tool
        
    raise ValueError(f"Tool with name {tool_name} not found")

tools = [get_text_length]

def main():
    print("Hello from react-langchain!")
    print(get_text_length.invoke({"text": "Amol"}))

    template = """
        Answer the following questions as best you can. You have access to the following tools:

        {tools}

        Use the following format:

        Question: the input question you must answer
        Thought: you should always think about what to do
        Action: the action to take, should be one of [{tool_names}]
        Action Input: the input to the action
        Observation: the result of the action
        ... (this Thought/Action/Action Input/Observation can repeat N times)
        Thought: I now know the final answer
        Final Answer: the final answer to the original input question

        Begin!

        Question: {input}
        Thought: {agent_scratchpad}
    """

    prompt = PromptTemplate.from_template(template=template).partial(
        tools=render_text_description(tools), tool_names = ",".join([t.name for t in tools])
        )
    
    # llm = ChatOpenAI(
    #     model="gpt-4o-mini", 
    #     temperature=0, 
    #     stop_sequences=["\nObservation"],
    #     callbacks=[AgentCallbackHandler()]
    #     )
    llm = ChatOllama(
        model="llama3.1:8b", 
        temperature=0, 
        stop=["\nObservation:"], 
        callbacks=[AgentCallbackHandler()]
        )
    intermediat_step = []

    agent = ({"input": lambda x:x["input"], "agent_scratchpad": lambda x: format_log_to_str(x["agent_scratchpad"])} | prompt | llm | ReActSingleInputOutputParser())

    agent_step = None
    while not isinstance(agent_step, AgentFinish):
        agent_step: Union[AgentAction, AgentFinish] = agent.invoke({"input": "What is the text length of 'DOG' in characters?", "agent_scratchpad": intermediat_step})
        print(agent_step)

        if isinstance(agent_step, AgentAction):
            tool_name = agent_step.tool
            tool_to_use = find_tool_by_name(tools=tools, tool_name=tool_name)
            tool_input = agent_step.tool_input

            observation = tool_to_use.func(str(tool_input))
            print(f"{observation}")
            intermediat_step.append((agent_step, str(observation)))

    if isinstance(agent_step, AgentFinish):
        print(agent_step.return_values)

if __name__ == "__main__":
    main()
