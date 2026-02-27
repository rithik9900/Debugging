
import os
from dotenv import load_dotenv
from crewai import Crew
from agents import create_agents
from tasks import create_tasks
from enhancements import save_analysis_result

load_dotenv()

def run():
    agents = create_agents()
    tasks = create_tasks(agents)
    crew = Crew(
        agents=agents,
        tasks=tasks,
        verbose=True
    )
    result = crew.kickoff()
    save_analysis_result("sample_document", result)
    print("\nFinal Result:\n", result)

if __name__ == "__main__":
    run()
print("API KEY:", os.getenv("OPENAI_API_KEY"))
