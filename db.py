import sqlite3
import json
from typing import List, Optional
from models import JobListing

class JobDatabase:
    def __init__(self, db_path="jobs.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS jobs
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      company TEXT,
                      title TEXT,
                      location TEXT,
                      description TEXT,
                      url TEXT,
                      source TEXT,
                      UNIQUE(company, title, location))''')
        conn.commit()
        conn.close()

    def add_job(self, job: JobListing) -> bool:
        """Returns True if job was added, False if it already exists."""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            c.execute("INSERT INTO jobs (company, title, location, description, url, source) VALUES (?, ?, ?, ?, ?, ?)",
                      (job.company, job.title, job.location, job.description, job.url, job.source))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        except Exception as e:
            print(f"Error adding job: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def get_all_jobs(self) -> List[JobListing]:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT company, title, location, description, url, source FROM jobs")
        rows = c.fetchall()
        conn.close()
        return [JobListing(company=r[0], title=r[1], location=r[2], description=r[3], url=r[4], source=r[5]) for r in rows]

    def check_exists(self, company: str, title: str, location: str) -> bool:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT 1 FROM jobs WHERE company=? AND title=? AND location=?", (company, title, location))
        exists = c.fetchone() is not None
        conn.close()
        return exists
