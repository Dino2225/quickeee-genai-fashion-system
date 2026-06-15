from app.agents.stylist_agent import (
    StylistAgent
)

agent = StylistAgent()

response = agent.recommend(
    """
I have navy chinos.
Need a shirt for a summer yacht party.
"""
)

print(response)