import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	EXASearchTool,
	ScrapeWebsiteTool
)
from dotenv import load_dotenv

load_dotenv()

EXA_API_KEY = os.getenv("EXA_API_KEY")
local_llm = LLM(
    model="ollama/gemma4:e2b",
    base_url=os.getenv("OLLAMA_BASE_URL", "http://host.docker.internal:11434"),
)
@CrewBase
class MovieToNovelAdapterCrew:
    """MovieToNovelAdapter crew"""
    @agent
    def movie_research_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["movie_research_specialist"],
            
            
            tools=[				EXASearchTool(),
				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=local_llm,
        )
    @agent
    def movie_to_novel_adaptation_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["movie_to_novel_adaptation_specialist"],
            
            
            tools=[				EXASearchTool(),
				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=local_llm,
        )

    @task
    def research_movie_details(self) -> Task:
        return Task(
            config=self.tasks_config["research_movie_details"],
            markdown=False,
            
            
        )
    
    @task
    def create_complete_novel_adaptation(self) -> Task:
        return Task(
            config=self.tasks_config["create_complete_novel_adaptation"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the MovieToNovelAdapter crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=local_llm,
        )


