from datetime import datetime, timedelta, date
from study_session_repository import StudySessionRepository
from validation_utils import validate_study_session

class StudySessionService:

    SPACED_REPETITION_INTERVALS = (1, 7, 30)

    def __init__(self, study_session_repository: StudySessionRepository):
        self.ssr = study_session_repository

    def find_today_study_sessions(self):
        today = datetime.today().strftime("%Y-%m-%d")

        return self.ssr.find_by_date('2025-10-19')

    def schedule_study_sessions(self, sessions: list[dict]):
        
        adjusted_sessions = []

        today = date.today()

        for session in sessions:
            adjusted_session = {
                "title": session.get("title"),
                "scheduled_at":  today + timedelta(days=session.get("interval_days")),
                "description": session.get("description")
            }

            adjusted_sessions.append(adjusted_session)

        for adjusted_session in adjusted_sessions:
            validation_errors = validate_study_session(adjusted_session)

            if validation_errors:
                for column, err in validation_errors.items():
                    return f"Error occurred in {column} - {err}"

        session_rows = [(
                    session_dict.get("title"), 
                    session_dict.get("scheduled_at"),
                    session_dict.get("description")
                    )  for session_dict in adjusted_sessions]
            
        self.ssr.insert_many(session_rows)

        