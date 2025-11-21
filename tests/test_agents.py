import unittest
import os

# Set dummy keys before importing agents which might trigger checks
os.environ["OPENAI_API_KEY"] = "sk-dummy"
os.environ["SERPER_API_KEY"] = "dummy"

from agents import create_agents
from crewai import Agent

from tools import DatabaseAddJobTool, DatabaseCheckJobTool, FileReadTool
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

class TestAgents(unittest.TestCase):
    def test_create_agents(self):
        agents = create_agents()
        self.assertEqual(len(agents), 5)
        
        scraper, analyzer, profile, recruiter, writer = agents
        
        # Test Scraper
        self.assertEqual(scraper.role, 'Job Scraper')
        self.assertEqual(len(scraper.tools), 4)
        self.assertTrue(any(isinstance(t, SerperDevTool) for t in scraper.tools))
        self.assertTrue(any(isinstance(t, ScrapeWebsiteTool) for t in scraper.tools))
        self.assertTrue(any(isinstance(t, DatabaseAddJobTool) for t in scraper.tools))
        self.assertTrue(any(isinstance(t, DatabaseCheckJobTool) for t in scraper.tools))

        # Test Analyzer
        self.assertEqual(analyzer.role, 'Job Analyzer')
        self.assertEqual(len(analyzer.tools), 1)
        self.assertTrue(any(isinstance(t, DatabaseCheckJobTool) for t in analyzer.tools))

        # Test User Profile
        self.assertEqual(profile.role, 'User Profile Advocate')
        self.assertEqual(len(profile.tools), 1)
        self.assertTrue(any(isinstance(t, FileReadTool) for t in profile.tools))
        
        # Test Recruiter
        self.assertEqual(recruiter.role, 'Critical Recruiter')
        self.assertTrue(recruiter.allow_delegation)
        self.assertEqual(len(recruiter.tools), 0)

        # Test Writer
        self.assertEqual(writer.role, 'Cover Letter Writer')
        self.assertEqual(len(writer.tools), 0)

if __name__ == '__main__':
    unittest.main()
