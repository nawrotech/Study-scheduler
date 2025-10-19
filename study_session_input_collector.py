

class StudySessionInputCollector:

    def prompt_for_title(self) -> str:
        while not (title := input("Enter session title: ").strip()):
            print("Title cannot be empty, try again")
        return title

    def prompt_for_description(self, message: str) -> str:
        while not (description := input(message).strip()):
            print("Description cannot be empty, try again")
        return description





