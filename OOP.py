"""Note-taking application with basic CRUD operations."""

import dataclasses
import datetime
import uuid


@dataclasses.dataclass
class Note:
    """Represents a single note with title, body, creation timestamp, and unique ID."""

    title: str
    body: str
    id: uuid.UUID = dataclasses.field(init=False)
    created_at: datetime.datetime = dataclasses.field(init=False)

    def __post_init__(self) -> None:
        """Initialize ID and creation timestamp after dataclass initialization."""
        self.created_at = datetime.datetime.now()
        self.id = uuid.uuid4()
    
class NoteApp:
    """Main application class for managing notes."""

    def __init__(self, author: str, notes: list[Note] | None = None) -> None:
        """Initialize the note app with an author and optional existing notes."""
        self.author = author
        self.notes: list[Note] = notes if notes is not None else []
        self.display_instructions()

    @staticmethod
    def display_commands() -> None:
        """Display available commands to the user."""
        print("\n")
        print("=" * 40)
        print("Choose a command:")
        print("1 -> Add a note")
        print("2 -> Remove a note")
        print("3 -> List all notes")
        print("4 -> Edit a note")
        print("0 -> Exit the program")
        print("=" * 40)
        print("\n")

    @staticmethod
    def display_instructions() -> None:
        """Display welcome message and initial instructions."""
        print("=" * 40)
        print("Welcome to the note app")
        print("=" * 40)
        NoteApp.display_commands()

    def add_note(self) -> None:
        """Prompt user to create and add a new note."""
        title: str = input("Enter the title of the note: ").strip()
        body: str = input("Enter the body of the note: ")

        new_note: Note = Note(title=title, body=body)
        self.notes.append(new_note)

        print(f"Note with id {new_note.id} has been added successfully")

    def display_notes(self, notes: list[Note]) -> None:
        """Display all notes with their index, creation time, title, and body."""
        if not notes:
            print("No notes to show")
            return

        for i, note in enumerate(self.notes, start=1):
            print(f"{i} ->(created at {note.created_at}) {note.title}: {note.body}")

    def edit_note(self) -> None:
        """Allow user to edit an existing note by selecting its index."""
        print("Here are all your notes. Which one do you want to edit?")
        self.display_notes(self.notes)

        try:
            note_index = int(input("Enter the index of the note you want to edit: "))
            new_title = input("Enter the new title of the note: ").strip()
            new_body = input("Enter the new body of the note: ")
            self.notes[note_index - 1].title = new_title
            self.notes[note_index - 1].body = new_body

        except ValueError:
            print("Invalid input. Please enter a valid index.")
            self.edit_note()
        except IndexError:
            print("Invalid index. Please enter a valid index.")
            self.edit_note()
        except Exception as e:
            print(f"An error occurred: {e}")
            self.edit_note()
        else:
            print(f"Note with id {self.notes[note_index - 1].id} has been updated successfully")
        finally:
            print("Returning to the main menu...")

    def delete_note(self) -> None:
        """Allow user to delete an existing note by selecting its index."""
        print("Here are all your notes. Which one do you want to delete?")
        self.display_notes(self.notes)

        try:
            note_index = int(input("Enter the index of the note you want to delete: "))
            deleted_note: Note = self.notes[note_index - 1]
            del self.notes[note_index - 1]

        except ValueError:
            print("Invalid input. Please enter a valid index.")
            self.delete_note()
        except IndexError:
            print("Invalid index. Please enter a valid index.")
            self.delete_note()
        except Exception as e:
            print(f"An error occurred: {e}")
            self.delete_note()
        else:
            print(f"Note with id {deleted_note.id} has been deleted successfully")
        finally:
            print("Returning to the main menu...")

    def select_option(self, user_input: str) -> None:
        """Execute the appropriate action based on user's menu selection."""
        if user_input == "1":
            self.add_note()
        elif user_input == "2":
            self.delete_note()
        elif user_input == "3":
            self.display_notes(self.notes)
        elif user_input == "4":
            self.edit_note()
        elif user_input == "0":
            print("Exiting the program... Goodbye!")
            exit()
        else:
            print("Invalid option. Please enter a valid option.")

    def run_app(self) -> None:
        """Run the main application loop."""
        while True:
            user_input = input("Enter your choice: ").strip()
            self.select_option(user_input)
            NoteApp.display_commands()

def main() -> None:
    """Initialize the application with sample notes and start the main loop."""
    sample_notes: list[Note] = [
        Note(title="first note", body="this is the body of the first note"),
        Note(title="second note", body="this is the body of the second note"),
        Note(title="third note", body="this is the body of the third note"),
    ]

    app: NoteApp = NoteApp(author="John", notes=sample_notes)
    app.run_app()


if __name__ == "__main__":
    main()

