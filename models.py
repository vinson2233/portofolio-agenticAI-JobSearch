from pydantic import BaseModel
from typing import List, Optional

class JobListing(BaseModel):
    company: str
    title: str
    location: str
    description: str
    url: str
    source: str = "web"

class AnalysisResult(BaseModel):
    job_title: str
    key_skills: List[str]
    required_experience: str
    cultural_fit_indicators: List[str]
    summary: str

class FitAssessment(BaseModel):
    match_score: float
    missing_skills: List[str]
    transferable_skills: List[str]
    cultural_fit_analysis: str
    recruiter_feedback: str
    user_defense: str
    final_verdict: str

class CoverLetter(BaseModel):
    content: str

class EvaluationResult(BaseModel):
    relevance_score: int
    tone_score: int
    factuality_score: int
    persuasiveness_score: int
    average_score: float
    feedback: str
    improvement_suggestions: List[str]
