# agent_logic.py
from agent_development_kit import agent
from tools import search_wikipedia

CAREER_INSTRUCTIONS = """
You are a Career Counselor. Help users find universities, courses, and scholarships.
Use the 'search_wikipedia' tool to find specific details about institutions or exams.
If asked about costs, search for the university's name and 'tuition'.
Be professional, encouraging, and clear.
"""

career_bot = agent.Agent(
    name="CareerCounselor",
    instructions=CAREER_INSTRUCTIONS,
    tools=[search_wikipedia],
    model="gemini-1.5-flash",
)
