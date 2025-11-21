# Agentic AI Portfolio Job Application Crew

This project implements an intelligent multi-agent system using [CrewAI](https://crewai.com) to automate the process of finding jobs, analyzing requirements, assessing candidate fit, and generating tailored cover letters.

## 🚀 Features

- **Job Scraping**: Automatically searches for and scrapes job listings based on user queries.
- **Job Analysis**: Analyzes job descriptions to extract key skills, experience requirements, and cultural fit indicators.
- **Fit Assessment**: Simulates a dialogue between a "Recruiter" and a "User Profile Advocate" to critically evaluate candidate fit.
- **Cover Letter Generation**: Crafts personalized, persuasive cover letters addressing specific job requirements and identified gaps.
- **Quality Evaluation**: Includes a separate evaluation pipeline to score and provide feedback on the generated cover letters.

## 📋 Prerequisites

- Python 3.10+
- [OpenAI API Key](https://platform.openai.com/) (for LLM)
- [Serper API Key](https://serper.dev/) (for Google Search)

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd agentic_ai_porotoflio
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables:**
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Open `.env` and add your API keys:
      ```env
      OPENAI_API_KEY=your_openai_api_key_here
      SERPER_API_KEY=your_serper_api_key_here
      ```

## 🏃 Usage

1.  **Prepare your CV:**
    - Place your CV text file in `data/user_profile/cv.txt` (or specify the path when running).

2.  **Run the application:**
    ```bash
    python main.py
    ```

3.  **Follow the prompts:**
    - Enter your job search query (e.g., "Senior Python Developer in London").
    - Confirm the path to your CV.

The crew will execute the following steps:
1.  Search for jobs.
2.  Analyze the most relevant job found.
3.  Assess your fit.
4.  Write a cover letter.
5.  Evaluate the result and print a report.

## 📂 Project Structure

- **`main.py`**: Entry point of the application. Orchestrates the CrewAI process.
- **`agents.py`**: Defines the agents (Scraper, Analyzer, Advocate, Recruiter, Writer).
- **`tasks.py`**: Defines the tasks for each agent.
- **`tools.py`**: Custom tools for database operations and file reading.
- **`models.py`**: Pydantic models for structured output.
- **`evaluation.py`**: Logic for evaluating the generated cover letter.
- **`db.py`**: Simple database interface for storing job listings.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
