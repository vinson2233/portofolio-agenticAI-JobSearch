import unittest
import os
import sqlite3
from db import JobDatabase
from models import JobListing

class TestJobDatabase(unittest.TestCase):
    def setUp(self):
        self.test_db = "test_jobs.db"
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        self.db = JobDatabase(db_path=self.test_db)

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_add_and_check_job(self):
        job = JobListing(
            company="Test Corp",
            title="Software Engineer",
            location="Remote",
            description="A test job.",
            url="http://example.com",
            source="test"
        )
        
        # Test adding
        self.assertTrue(self.db.add_job(job))
        
        # Test checking existence
        self.assertTrue(self.db.check_exists("Test Corp", "Software Engineer", "Remote"))
        self.assertFalse(self.db.check_exists("Test Corp", "Janitor", "Remote"))
        
        # Test duplicate add
        self.assertFalse(self.db.add_job(job))

    def test_get_all_jobs(self):
        job1 = JobListing(company="A", title="B", location="C", description="D", url="E", source="F")
        job2 = JobListing(company="X", title="Y", location="Z", description="W", url="V", source="U")
        
        self.db.add_job(job1)
        self.db.add_job(job2)
        
        jobs = self.db.get_all_jobs()
        self.assertEqual(len(jobs), 2)
        self.assertEqual(jobs[0].company, "A")
        self.assertEqual(jobs[1].company, "X")

if __name__ == '__main__':
    unittest.main()
