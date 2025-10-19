from database import Database
from datetime import datetime
import validation_utils

class StudySessionRepository:

    def __init__(self, db: Database):
        self.db = db

    def create_table(self):
        return self.db.execute(f'''
            CREATE TABLE study_session
            (id INTEGER PRIMARY KEY, 
            title TEXT NOT NULL, 
            scheduled_at TEXT NOT NULL, 
            description NOT NULL)''')

    def insert(self, title, scheduled_at, description) -> None:

        self.db.execute('''
            INSERT INTO study_session(title, scheduled_at, description) 
            VALUES(?, ?, ?)''', (title, scheduled_at, description)
        )

    def insert_many(self, sessions_data: list[tuple]):

        self.db.execute_many('''
            INSERT INTO study_session(title, scheduled_at, description) 
            VALUES(?, ?, ?)''', sessions_data)


    def find_by_date(self, date: str) -> str | list[tuple]:

        return self.db.query('''
            SELECT * 
            FROM study_session
            WHERE scheduled_at = :scheduled_at    
        ''', (date,))

   

    def find_all_sessions(self) -> list[tuple]:

        return self.db.query('''
            SELECT * 
            FROM study_session
        ''')
    




