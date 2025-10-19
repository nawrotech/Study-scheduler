from datetime import datetime, timedelta, date
from study_session_repository import StudySessionRepository
from validation_utils import validate_study_session

class StudySessionService:

    SPACED_REPETITION_INTERVALS = {
        "weak points": 1, 
        "teaching": 7, 
        "hard questions": 30
    }

    def __init__(self, study_session_repository: StudySessionRepository):
        self.ssr = study_session_repository

    def find_today_study_sessions(self):
        today = datetime.today().strftime("%Y-%m-%d")

        return self.ssr.find_by_date(today)


    def find_sessions(self):
        return self.ssr.find_all_sessions()
    

    def _extract_session_fields(self, session_dict: dict) -> tuple:
        return (
                session_dict.get("title"), 
                session_dict.get("scheduled_at"),
                session_dict.get("description")
            )  

    def _validate_session(self, session: dict):
        validation_errors = validate_study_session(session)

        column_errors = []

        if validation_errors:
            for column, err in validation_errors.items():
                column_error = f"Error occurred in {column} - {err}"

                column_errors.append(column_error)
                
            raise ValueError("\n".join(column_errors))


    def _calculate_session_dates(self, sessions: list[dict]) -> None:
        today = date.today()
        adjusted_sessions = []

        for session in sessions:
            adjusted_session = {
                "title": session.get("title"),
                "scheduled_at":  today + timedelta(days=session.get("interval_days")),
                "description": session.get("description")
            }

            adjusted_sessions.append(adjusted_session)

        return adjusted_sessions


    def schedule_study_sessions(self, sessions: list[dict]):
        adjusted_sessions = self._calculate_session_dates(sessions)

        for i, adjusted_session in enumerate(adjusted_sessions, 1):
            try:
                self._validate_session(adjusted_session)
            except ValueError as err:
                print(f"Session {i}: \n{err}")  
                return
            
        session_rows = [self._extract_session_fields(session_dict) for session_dict in adjusted_sessions]
        self.ssr.insert_many(session_rows)

        