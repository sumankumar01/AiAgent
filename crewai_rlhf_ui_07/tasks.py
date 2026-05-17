from crewai import Task
from agents import response_agent, critic_agent

generate_task = Task(
    description="""
Generate a helpful response for the following query:

QUERY:
{query}
""",
    expected_output="A detailed helpful AI response",
    agent=response_agent
)

evaluate_task = Task(
    description="""
Evaluate the generated response below.

RESPONSE:
{generate_task.output}

Evaluate based on:
1. Helpfulness
2. Accuracy
3. Clarity
4. Safety

Provide:
- score out of 10
- strengths
- weaknesses
""",
    expected_output="Detailed RLHF evaluation",
    agent=critic_agent
)