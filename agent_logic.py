import vertexai
from agent_development_kit import agent
from tools import search_wikipedia

# Initialize Vertex AI explicitly
vertexai.init(project="delta-heading-491812-s6", location="us-central1")

CAREER_INSTRUCTIONS = """
You are a professional Career Counselor. 
1. Help users find universities and career paths.
2. Use 'search_wikipedia' for tuition, exams, and scholarship details.
3. Be helpful and provide structured advice.
"""

# Initialize the agent
career_bot = agent.Agent(
    name="CareerCounselor",
    instructions=CAREER_INSTRUCTIONS,
    tools=[search_wikipedia],
    model="gemini-1.5-flash",
)
