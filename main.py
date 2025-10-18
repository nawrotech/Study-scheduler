from study_session_repository import StudySessionRepository
from database import Database
from study_session_service import StudySessionService
from study_session_menu import StudySessionMenu
from study_session_input_collector import StudySessionInputCollector

if __name__ == '__main__':
    db = Database("study_scheduler")
    study_session_repository = StudySessionRepository(db)
    study_session_service = StudySessionService(study_session_repository)
    study_session_input_collector = StudySessionInputCollector()
    study_session_menu = StudySessionMenu(db, study_session_input_collector, study_session_service)
    study_session_menu.show_main_menu()



