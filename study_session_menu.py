from database import Database
from study_session_input_collector import StudySessionInputCollector
from study_session_service import StudySessionService
from study_session_repository import StudySessionRepository

class StudySessionMenu:
    
    def __init__(self, 
        db: Database, 
        input_collector: StudySessionInputCollector,
        study_session_service: StudySessionService
        ):
        self.db = db
        self.input_collector = input_collector
        self.study_session_service = study_session_service

    
    def show_main_menu(self) -> None:
        """Display main menu and handle selection."""
        try:
            while True:
                print("\n" + "=" * 40)
                print("Study Session Manager")
                print("=" * 40)
                print("1. Create new session")
                print("2. View all sessions")
                print("3. Find sessions by date")
                print("4. Delete session")
                print("5. Exit")
                print("=" * 40)
                
                choice = input("\nSelect option (1-5): ").strip()
                
                if choice == '1':
                    self.handle_create_session()
                elif choice == '2':
                    self.handle_view_all_sessions()
                elif choice == '3':
                    self.handle_find_by_date()
                elif choice == '4':
                    self.handle_delete_session()
                elif choice == '5':
                    print("\nGoodbye!")
                    break
                else:
                    print("✗ Invalid option. Please select 1-5.")
        except KeyboardInterrupt:
            print("\nGoodbye") 


    def handle_create_session(self):
        
        sessions = []

        for i, days_interval in enumerate(self.study_session_service.SPACED_REPETITION_INTERVALS, 1):

            session = {
                "interval_days": days_interval,
                "title": self.input_collector.prompt_for_title(),
                "description": self.input_collector.prompt_for_description()
            }

            sessions.append(session)
        
        print(self.study_session_service.schedule_study_sessions(sessions))





        