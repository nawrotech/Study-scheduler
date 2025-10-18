

class StudySessionInputCollector:

    @staticmethod
    def prompt_for_title() -> str:
        while not (title := input("Enter session title: ").strip()):
            print("Title cannot be empty, try again")
        return title

    @staticmethod
    def prompt_for_description() -> str:
        while not (description := input("Enter session description: ").strip()):
            print("Description cannot be empty, try again")
        return description


    def collect_study_session_data(self) -> dict:
        return {
            "title": self.prompt_for_title(),
            "description": self.prompt_for_description()
        }


