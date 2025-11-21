from crewai import Agent, Task
from models import EvaluationResult

def create_evaluation_task(cover_letter_content, job_description, user_cv_content):
    judge_agent = Agent(
        role='Impartial Evaluator',
        goal='Objectively evaluate the quality of the cover letter against the job description and user profile.',
        backstory='You are a senior hiring manager and AI ethics auditor. You evaluate candidates with strict neutrality, looking for evidence, relevance, and professional tone.',
        verbose=True,
        allow_delegation=False
    )

    evaluation_task = Task(
        description=f'''
        Evaluate the following cover letter based on the provided job description and user CV.
        
        **Job Description**:
        {job_description}
        
        **User CV**:
        {user_cv_content}
        
        **Cover Letter**:
        {cover_letter_content}
        
        **Rubric**:
        1. **Relevance (1-10)**: Does it address the specific requirements in the JD?
        2. **Tone (1-10)**: Is it professional, confident, yet humble?
        3. **Factuality (1-10)**: Does it hallucinate skills not present in the CV? (10 = No hallucinations).
        4. **Persuasiveness (1-10)**: Would you interview this person?
        
        Provide a detailed breakdown of the score and specific suggestions for improvement.
        ''',
        expected_output='A structured evaluation report with scores and feedback.',
        agent=judge_agent,
        output_pydantic=EvaluationResult # Enforce structured output
    )

    return judge_agent, evaluation_task
