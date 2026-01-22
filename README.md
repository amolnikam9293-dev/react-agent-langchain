🧠 ReAct Agent with LangChain (Ollama/OpenAI)

This project demonstrates how to build a ReAct-style reasoning agent using LangChain that can interact with tools, reason step-by-step, and arrive at a final answer using a loop-based execution model.

It showcases:

Tool creation with LangChain

ReAct prompting and parsing

Agent loop execution

Integration with Ollama (llama3.1) or OpenAI

Manual control over agent actions and observations

🚀 Features

🔧 Custom tool: get_text_length

🤖 ReAct-style agent reasoning loop

🧩 Action/Observation parsing using ReActSingleInputOutputParser

🔄 Manual agent execution cycle

🧠 Works with both:

Ollama (llama3.1)

OpenAI GPT models

📝 Callback support for debugging and tracing

📁 Project Structure
.
├── main.py # Core ReAct agent implementation
├── callbacks.py # Custom callback handler for debugging/logging
├── .env # Environment variables (API keys, etc.)
└── README.md # Project documentation

🛠️ Tools
get_text_length

A simple custom LangChain tool that returns the number of characters in a given string.

@tool
def get_text_length(text: str) -> int:
"""Returns the length of a text by characters"""

⚙️ Setup Instructions
1️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate # macOS/Linux
venv\Scripts\activate # Windows

2️⃣ Install dependencies
pip install langchain langchain-openai langchain-ollama python-dotenv

3️⃣ Setup environment variables

Create a .env file:

For OpenAI:

OPENAI_API_KEY=your_openai_api_key_here

For Ollama:
Ensure Ollama is installed and running:

ollama run llama3.1

▶️ Running the Agent
python main.py

You should see:

The agent thinking

Selecting the get_text_length tool

Executing it

Producing a final answer

🧠 How It Works
Agent Flow

User question is passed into the ReAct prompt

LLM generates:

Thought

Action

Action Input

Tool is executed manually

Observation is appended to the scratchpad

Loop continues until Final Answer is reached

🔄 ReAct Prompt Format

The agent follows this strict reasoning format:

Question:
Thought:
Action:
Action Input:
Observation:
...
Final Answer:

This ensures transparency and debuggability of the reasoning process.

🔍 Switching Between Models
Use OpenAI (Recommended for stable ReAct)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

Use Ollama (Local LLM)
llm = ChatOllama(model="llama3.1:8b", temperature=0)

⚠️ Ollama does not reliably support stop sequences, so parsing happens after full generation.

🧪 Example Output
Thought: I should use the get_text_length tool
Action: get_text_length
Action Input: DOG
Observation: 3
Final Answer: The text length of 'DOG' is 3.

📌 Notes

This project intentionally avoids LangChain's AgentExecutor for learning purposes.

Demonstrates a manual agent loop, which is ideal for:

Debugging

Custom behavior

Learning agent internals

Ollama models may require relaxed parsing compared to OpenAI models.

📚 Learning Goals

This project is ideal if you want to understand:

How ReAct agents work internally

How tools are selected and executed

How LLM reasoning can be controlled step-by-step

How LangChain agents work under the hood

🧩 Possible Enhancements

Add more tools (e.g. calculator, web search)

Add iteration limits

Add streaming output

Convert to tool-calling agents

Add structured output (Pydantic)

🤝 Contributing

Feel free to:

Fork

Improve parsing

Add more tools

Enhance prompt robustness
