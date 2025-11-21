from crewai.tools import BaseTool
from db import JobDatabase
from models import JobListing
import os

class DatabaseAddJobTool(BaseTool):
    name: str = "Add Job to Database"
    description: str = "Adds a job listing to the database. Input should be a dictionary with keys: company, title, location, description, url, source."

    def _run(self, company: str, title: str, location: str, description: str, url: str, source: str = "web") -> str:
        db = JobDatabase()
        job = JobListing(company=company, title=title, location=location, description=description, url=url, source=source)
        if db.add_job(job):
            return "Job added successfully."
        else:
            return "Job already exists."

class DatabaseCheckJobTool(BaseTool):
    name: str = "Check Job in Database"
    description: str = "Checks if a job already exists in the database. Input: company, title, location."

    def _run(self, company: str, title: str, location: str) -> str:
        db = JobDatabase()
        if db.check_exists(company, title, location):
            return "Job exists."
        else:
            return "Job does not exist."

import pypdf

class FileReadTool(BaseTool):
    name: str = "Read File"
    description: str = "Reads the content of a file. Input: file_path. Supports .txt, .md, and .pdf files."

    def _run(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            return f"File not found: {file_path}"
        
        try:
            if file_path.lower().endswith('.pdf'):
                text = ""
                with open(file_path, 'rb') as f:
                    reader = pypdf.PdfReader(f)
                    for page in reader.pages:
                        text += page.extract_text() + "\n"
                return text
            else:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
        except Exception as e:
            return f"Error reading file: {e}"
