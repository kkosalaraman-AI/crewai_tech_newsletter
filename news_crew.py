from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool
from datetime import date

# Load environment variables
load_dotenv()

# Get today's date dynamically
today = date.today().isoformat()

# Initialize the LLM
llm = LLM(
    model="gpt-4.1-mini"
)

# Initialize the web search tool
search = SerperDevTool()

# Create the Researcher Agent
researcher = Agent(
    role="Technology News Researcher",
    goal="Find today's top 3 technology news stories",
    backstory="You are an experienced technology news researcher who finds accurate and relevant news from reliable sources.",
    llm=llm,
    tools=[search],
    verbose=False
)

# Create the Writer Agent
writer = Agent(
    role="Technology Newsletter Writer",
    goal="Convert research findings into a concise 5-line technology newsletter",
    backstory="You are an experienced technology newsletter writer who simplifies complex news into clear and concise content.",
    llm=llm,
    verbose=False
)

# Display status after the Researcher task
def research_completed(output):
    print("[Researcher] Research task completed.")
    print("[Writer] Drafting the newsletter...", flush=True)

# Define the Researcher Task
find = Task(
    description=f"""Use the web search tool to find the top 3 technology news stories published strictly on {today}.

    Follow these instructions:
    - Include {today} in the search query.
    - Select only stories published on {today}.
    - Reject stories published on any other date.
    - Search again if fewer than 3 matching stories are found.
    - Do not invent publication dates or source URLs.
    - Do not treat a date in a URL alone as proof of publication.""",
    expected_output=f"""Exactly 3 technology news stories
    published on {today}, each containing:
    - Headline
    - One-sentence summary
    - Publication date
    - Direct news article URL

    If fewer than 3 stories can be verified, report insufficient
    verified news instead of including outdated stories.""",
    agent=researcher,
    callback=research_completed
)

# Define the Writer Task
write = Task(
    description="Convert the research findings into a concise technology newsletter using only the information provided by the Researcher.",
    expected_output="""Exactly 5 lines in the following format:
Line 1: Tech in 5 lines
Line 2: 1. First news story in one sentence, maximum 15 words
Line 3: 2. Second news story in one sentence, maximum 15 words
Line 4: 3. Third news story in one sentence, maximum 15 words
Line 5: Why it matters: One short sentence, maximum 10 words

Do not include blank lines, additional headings or explanations.
Follow all word limits strictly.""",
    agent=writer,
    context=[find]
)

# Create the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=False
)

# Execute the Crew
print("[Researcher] Searching the web...", flush=True)
result = crew.kickoff()

# Print the final result
print(result)