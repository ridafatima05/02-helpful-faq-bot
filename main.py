from agents import Runner, set_tracing_disabled
from my_agents.helpful_agent import helpful_agent

set_tracing_disabled(True)
result = Runner.run_sync(
    starting_agent=helpful_agent,
    input="What can you do?"
)

print(result.final_output)