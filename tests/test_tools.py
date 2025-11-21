import unittest
import os
from tools import FileReadTool, DatabaseAddJobTool, DatabaseCheckJobTool
from db import JobDatabase

class TestTools(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_tool_file.txt"
        with open(self.test_file, "w") as f:
            f.write("Test content")
            
        self.test_db_path = "test_tools_jobs.db"
        # Patch the DB path for the tools is hard because they instantiate JobDatabase internally with default arg.
        # We might need to monkeypatch or modify the tool to accept a db_path, or just let it use the default and clean up.
        # For simplicity, we'll let it use 'jobs.db' but we should be careful not to mess up user data.
        # BETTER APPROACH: The tools import JobDatabase from db. We can mock it or just accept we are testing the integration.
        # Let's try to use a temporary DB by modifying the class attribute if possible, or just clean up 'jobs.db' if it's a test env.
        # Actually, let's just test FileReadTool for now as it's safer and requested.
        pass

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_file_read_tool(self):
        tool = FileReadTool()
        content = tool._run(self.test_file)
        self.assertEqual(content, "Test content")
        
        missing = tool._run("non_existent.txt")
        self.assertTrue("File not found" in missing)

    # We can add PDF test here if we create a dummy PDF, but we did that in verification script.
    # Let's keep it simple.

if __name__ == '__main__':
    unittest.main()
