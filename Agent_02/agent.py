from google.adk.agents.llm_agent import Agent
from google.adk.agents.sequential_agent import SequentialAgent

model='gemini-2.0-flash-lite'

# 1. The Converter date format
date_converter = Agent(
    model=model, name='date_converter',
    instruction='Convert the given date format in YYYY-MM-DD.' )

# 2. Updated partition converter
partition_converter = Agent(model=model, name='partition_converter',
    instruction='Convert the Given Date into Year, Month and Date' )

# 3. The Agent Sequential
root_agent = SequentialAgent(name='date_agent',
    sub_agents=[date_converter, partition_converter] )