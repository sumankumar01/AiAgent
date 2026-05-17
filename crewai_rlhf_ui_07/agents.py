from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

response_agent = Agent(
    role="AI Assistant",
    goal="Generate helpful and accurate responses",
    backstory=(
        "You are an advanced AI assistant trained with RLHF."
    ),
    verbose=True,
    allow_delegation=False
)

critic_agent = Agent(
    role="RLHF Critic",
    goal="Evaluate AI responses using human preference metrics",
    backstory=(
        "You are an expert evaluator for reinforcement learning "
        "from human feedback systems."
    ),
    verbose=True,
    allow_delegation=False
)