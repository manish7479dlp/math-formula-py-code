from google.adk.agents.llm_agent import Agent
from google.adk.tools import AgentTool
from my_agent.instruction import FORMULA_INSTRUCTION, CODE_EXECUTOR_INSTRUCTION
from my_agent.tools import execute_python_code

code_executor_agent = Agent(
    model='gemini-2.5-flash',
    name='code_executor_agent',
    description=(
        'Executes Python code and returns the actual computed output. '
        'Call this agent with the complete Python code string to run it.'
    ),
    instruction=CODE_EXECUTOR_INSTRUCTION,
    tools=[execute_python_code],
)

formula_agent = Agent(
    model='gemini-2.5-flash',
    name='formula_agent',
    description=(
        'Converts LaTeX mathematical formulas into Python code. '
        'First collects required input variable values from the user, '
        'then generates the code and delegates execution to code_executor_agent.'
    ),
    instruction=FORMULA_INSTRUCTION,
    tools=[AgentTool(agent=code_executor_agent)],
)

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Math formula agent: converts LaTeX to Python and executes it.',
    instruction='You are a helpful assistant. Delegate all user requests to formula_agent.',
    sub_agents=[formula_agent],
)
