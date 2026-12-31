\# CrewAI Tech Newsletter



\## Overview



A multi-agent AI application that retrieves the latest technology

news using web search and generates a concise five-line newsletter.



Developed as part of the Social Eagle GenAI Architect Program

\- Week 4, Day 4 Assignment.



\## Features



\- Two specialized AI agents: Researcher and Writer.

\- Real-time web search using SerperDevTool.

\- Dynamic date-based news retrieval.

\- Sequential task execution using CrewAI.

\- Task context for agent collaboration.

\- Task callbacks for execution status messages.

\- Structured five-line newsletter with word limits.

\- Secure API key configuration using environment variables.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12 | Application development |

| CrewAI | Multi-agent orchestration |

| crewai-tools | Web search integration |

| OpenAI GPT-4.1-mini | Language model |

| Serper API | Real-time web search |

| python-dotenv | Environment variable management |



\## Application Workflow



```mermaid

flowchart TD

&#x20;   A\[Start Application] --> B\[Get Current Date]

&#x20;   B --> C\[Researcher Agent]

&#x20;   C --> D\[Serper Web Search]

&#x20;   D --> E\[Three Technology News Stories]

&#x20;   E --> F\[Pass Research Findings via Task Context]

&#x20;   F --> G\[Writer Agent]

&#x20;   G --> H\[Five-Line Newsletter]

```



\## Agent Responsibilities



| Agent | Responsibility | Tools |

|---|---|---|

| Researcher | Find three current technology news stories | SerperDevTool |

| Writer | Convert research findings into a concise newsletter | None |



\## Project Structure



```text

crewai\_tech\_newsletter/

├── .env.example

├── .gitignore

├── README.md

├── requirements.txt

└── news\_crew.py

```



\## Installation and Setup



\### 1. Create a virtual environment



```bash

python -m venv venv312

```



\### 2. Activate the virtual environment (Windows CMD)



```cmd

venv312\\Scripts\\activate.bat

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure API keys



Create a `.env` file using `.env.example` as a reference.



```env

OPENAI\_API\_KEY=your\_openai\_api\_key

SERPER\_API\_KEY=your\_serper\_api\_key

```



Obtain API keys from:



\- OpenAI: https://platform.openai.com/

\- Serper: https://serper.dev/



\### 5. Run the application



```bash

python news\_crew.py

```



\## Expected Output



```text

\[Researcher] Searching the web...

\[Researcher] Research task completed.

\[Writer] Drafting the newsletter...

Tech in 5 lines

1\. First technology news story.

2\. Second technology news story.

3\. Third technology news story.

Why it matters: Overall significance of the news.

```



Set verbose=True to view detailed CrewAI execution logs.

Set verbose=False to view a cleaner output with status messages.



\## Key Learning Outcomes



\- Creating multi-agent workflows using CrewAI.

\- Configuring agent roles, goals and backstories.

\- Integrating an LLM and external web search tools.

\- Implementing sequential processes.

\- Passing task outputs using context.

\- Using task callbacks for execution status.

\- Improving output consistency through prompt engineering.

\- Debugging API authentication errors.

\- Managing API credentials securely.



\## Testing and Limitations



\- Successfully tested multiple sequential crew executions.

\- Validated the five-line newsletter output format.

\- Tested verbose and non-verbose execution modes.

\- News publication dates require independent source verification.

\- Different-day testing is pending.

\- LLM-generated content may require manual fact-checking.



\## Security



API keys are loaded from environment variables.

The actual `.env` file is excluded from version control

using `.gitignore`.



\## Author



Kosalaraman K



Social Eagle GenAI Architect Program

\- Week 4, Day 4

