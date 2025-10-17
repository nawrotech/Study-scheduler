from Database import Database
from datetime import datetime
import validation_utils

class StudySessionRepository:

    def __init__(self, db: Database, table_name: str = "study_session"):
        self.table_name = table_name
        self.db = db
        self.create()

    def create(self):
        return self.db.execute(f"CREATE TABLE {self.table_name}(id INTEGER PRIMARY KEY, title TEXT NOT NULL, scheduled_at TEXT NOT NULL, description NOT NULL)")

    def create_study_session(self, study_session_data: dict):

        validation_errors = validation_utils.validate_study_session(study_session_data)

        if validation_errors:
            for column, err in validation_errors.items():
                print(f"Error occurred in {column} - {err}")
        else:
            title, scheduled_at, description = study_session_data.values()
            self.db.execute(f"INSERT INTO {self.table_name}(title, scheduled_at, description) VALUES(?, ?, ?)", (title, scheduled_at, description))




if __name__ == "__main__":
    db = Database("study_scheduler")
    study_session = StudySessionRepository(db)
    study_session.create_study_session({
        "title": "English words!",
        "date": "2025-10-21",
        "description": "lorem ipsum valdele"
    })


