import os
from crewai import Crew, Process
from dotenv import load_dotenv
from agents import create_agents
from tasks import create_tasks

# Load environment variables
load_dotenv()

def main():
    print("## Welcome to the Agentic AI Portfolio Job Application Crew ##")
    print("---------------------------------------------------------------")

    # Check for API keys
    if not os.getenv("OPENAI_API_KEY"):
        print("WARNING: OPENAI_API_KEY not found in environment variables.")
    if not os.getenv("SERPER_API_KEY"):
        print("WARNING: SERPER_API_KEY not found in environment variables.")

    job_search_query = input("Enter the job search query (e.g., 'Senior Python Developer in London'): ")
    user_cv_path = input("Enter the path to your CV/Profile file (default: 'data/user_profile/cv.txt'): ") or "data/user_profile/cv.txt"

    if not os.path.exists(user_cv_path):
        print(f"Error: CV file not found at {user_cv_path}")
        return

    # Create Agents
    agents = create_agents()
    
    # Create Tasks
    tasks = create_tasks(agents, job_search_query, user_cv_path)

    # Instantiate Crew
    crew = Crew(
        agents=agents,
        tasks=tasks,
        verbose=True, # You can set it to 1 or 2 to different logging levels
        process=Process.sequential,
        tracing=True
    )

    # Kickoff
    result = crew.kickoff()

    print("\n\n########################")
    print("## Here is the result ##")
    print("########################\n")
    print(result)

    # --- Evaluation Phase ---
    print("\n\n########################")
    print("## Starting Evaluation ##")
    print("########################\n")
    
    from evaluation import create_evaluation_task
    from tools import FileReadTool
    
    # We need to extract the job description and user CV content again or pass them through.
    # Ideally, we should have these available. 
    # For this MVP, we'll re-read the CV and assume the job description is in the result or we can just pass the search query as a proxy if we don't have the full text easily accessible from the previous tasks without more complex state management.
    # However, the 'analyze_task' output usually contains the analysis, not the full JD.
    # Let's try to get the full JD from the scraper agent's output if possible, or just use the analysis as the "Job Description" for the judge (which is actually better as it's what the writer used).
    
    # Let's assume 'result' is the cover letter content (since it's the output of the last task).
    # With output_pydantic, result might be a CoverLetter object.
    if hasattr(result, 'content'):
        cover_letter_content = result.content
    elif hasattr(result, 'pydantic') and hasattr(result.pydantic, 'content'): # CrewAI Output object sometimes wraps it
        cover_letter_content = result.pydantic.content
    else:
        cover_letter_content = str(result)
    
    # Get CV content
    file_tool = FileReadTool()
    cv_content = file_tool._run(user_cv_path)
    
    # For JD, we'll use the output of the analyze task. 
    # But CrewAI kickoff returns the output of the *last* task.
    # To get intermediate outputs, we'd need to access task.output.
    # Let's iterate through tasks to find the analyze_task output.
    analyze_task_output = "Job Analysis not found."
    for task in tasks:
        if "Analyze the job description" in task.description:
            analyze_task_output = task.output
            break
            
    judge_agent, eval_task = create_evaluation_task(cover_letter_content, str(analyze_task_output), cv_content)
    
    eval_crew = Crew(
        agents=[judge_agent],
        tasks=[eval_task],
        verbose=True,
        process=Process.sequential
    )
    
    eval_result = eval_crew.kickoff()
    
    print("\n\n#############################")
    print("## Evaluation Report ##")
    print("#############################\n")
    print(f"Score: {eval_result.average_score}/10")
    print(f"Feedback: {eval_result.feedback}")
    print("Suggestions:")
    for suggestion in eval_result.improvement_suggestions:
        print(f"- {suggestion}")

if __name__ == "__main__":
    main()
