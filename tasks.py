from crewai import Task
from models import AnalysisResult, FitAssessment, CoverLetter

def create_tasks(agents, job_search_query, user_cv_path):
    scraper_agent, analyzer_agent, user_profile_agent, recruiter_agent, writer_agent = agents

    scrape_task = Task(
        description=f'Search for "{job_search_query}" jobs. Scrape the details and save unique listings to the database. Focus on the top 3 most relevant listings.',
        expected_output='A list of saved job listings with their details.',
        agent=scraper_agent
    )

    # Note: For the flow, we might need to iterate over jobs. 
    # For simplicity in this MVP, we might just pick the "best" one found or the last one added to analyze.
    # Or we pass the job description directly to the next task.
    
    analyze_task = Task(
        description='Analyze the job description of the most recently added job. Extract key skills, experience required, and cultural fit indicators.',
        expected_output='A structured analysis of the job requirements.',
        agent=analyzer_agent,
        context=[scrape_task],
        output_pydantic=AnalysisResult
    )

    fit_assessment_task = Task(
        description=f'''
        Conduct a detailed assessment of the user's fit for the job through a dialogue with the User Profile Advocate.
        
        1.  **Initial Analysis**: You (Recruiter) analyze the job requirements and identify potential gaps.
        2.  **Challenge**: Ask the User Profile Advocate to defend the user's profile against these specific gaps.
        3.  **Defense**: The User Profile Advocate (delegated) must read the CV at {user_cv_path} and provide a strong defense, highlighting transferable skills or relevant experience that might not be obvious.
        4.  **Final Verdict**: You (Recruiter) evaluate the defense and provide a final summary of the fit, explicitly stating what is still missing and what was successfully defended.
        
        Your output must include the transcript of this conversation (Critique -> Defense -> Verdict).
        ''',
        expected_output='A transcript of the dialogue between Recruiter and User Profile Advocate, followed by a final fit assessment summary.',
        agent=recruiter_agent,
        context=[analyze_task],
        output_pydantic=FitAssessment
    )

    write_task = Task(
        description='Write a tailored cover letter for the job. Use the job analysis and the fit assessment (including the recruiter\'s concerns and the user\'s defense) to craft a compelling narrative. Address the gaps honestly but confidently.',
        expected_output='A professional and persuasive cover letter in markdown format.',
        agent=writer_agent,
        context=[analyze_task, fit_assessment_task],
        output_pydantic=CoverLetter
    )

    return [scrape_task, analyze_task, fit_assessment_task, write_task]
