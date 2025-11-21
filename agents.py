from crewai import Agent
from tools import DatabaseAddJobTool, DatabaseCheckJobTool, FileReadTool
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

# Initialize tools
db_add_tool = DatabaseAddJobTool()
db_check_tool = DatabaseCheckJobTool()
file_read_tool = FileReadTool()
search_tool = SerperDevTool() # Requires SERPER_API_KEY
scrape_tool = ScrapeWebsiteTool()

def create_agents():
    scraper_agent = Agent(
        role='Job Scraper',
        goal='Find relevant job listings and store them in the database.',
        backstory='You are an expert at finding hidden job opportunities on the web.',
        tools=[search_tool, scrape_tool, db_add_tool, db_check_tool],
        verbose=True,
        allow_delegation=False
    )

    analyzer_agent = Agent(
        role='Job Analyzer',
        goal='Analyze job descriptions to extract key skills and requirements.',
        backstory='You are a meticulous analyst who can break down complex job descriptions into actionable insights.',
        tools=[db_check_tool], # Maybe needs read access to DB? Or just receives text.
        verbose=True,
        allow_delegation=False
    )

    user_profile_agent = Agent(
        role='User Profile Advocate',
        goal='Represent the user and highlight their fit for the job.',
        backstory='You know the user\'s CV and cover letters inside out. You are their biggest fan and advocate.',
        tools=[file_read_tool],
        verbose=True,
        allow_delegation=True
    )

    recruiter_agent = Agent(
        role='Critical Recruiter',
        goal='Critically evaluate the user\'s fit for the job and identify gaps.',
        backstory='You are a tough recruiter who looks for reasons to reject candidates. You want to see a perfect match.',
        verbose=True,
        allow_delegation=True
    )

    writer_agent = Agent(
        role='Cover Letter Writer',
        goal='Write a compelling cover letter that addresses the recruiter\'s concerns.',
        backstory='You are a persuasive writer who can craft a narrative that bridges the gap between the user and the job.',
        verbose=True,
        allow_delegation=False
    )

    return scraper_agent, analyzer_agent, user_profile_agent, recruiter_agent, writer_agent
