# function_save
import os
def save_melodies(melodies: list[list[tuple[str, float | None]]], path: str = "data/melodies.txt") -> bool:
    """
    Save melody data to a file. Supports cases where notes may not have a duration.

    Args:
        melodies (list[list[tuple[str, float | None]]]): Each melody is a list of tuples (note, duration or None).
        path (str): The file path where the melodies will be saved.

    Returns:
        bool: Returns True if saving succeeds, False otherwise.
    """
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(path), exist_ok=True)

        # Write melodies to the file
        with open(path, "w") as file:
            for melody in melodies:
                line = []
                for note, duration in melody:
                    if duration is not None:
                        line.append(f"{note}_{duration}")  # Include duration if available
                    else:
                        line.append(note)  # Only include the note if no duration
                file.write(" ".join(line) + "\n")
        return True
    except Exception as e:
        print(f"Error saving melodies: {e}")
        return False

# function_load

import os
def load_melodies(path: str = "data/melodies.txt") -> list[list[tuple[str, float | None]]] | bool:
    """
    Load melody data from a file. If a note includes duration, return a tuple (note, duration); 
    otherwise, return a tuple (note, None).

    Args:
        path (str): The file path to load melodies from.

    Returns:
        list[list[tuple[str, float | None]]] | bool: A list of melodies if successful, or False on failure.
    """
    try:
        with open(path, "r") as file:
            melodies = []
            for line in file:
                melody = []
                for note_duration in line.strip().split():
                    # Check if the note includes a duration
                    if "_" in note_duration:
                        note, duration = note_duration.split("_")
                        melody.append((note, float(duration)))  # With duration
                    else:
                        melody.append((note_duration, None))  # Without duration
                melodies.append(melody)
            return melodies
    except FileNotFoundError:
        print(f"File not found: {path}")
        return False
    except Exception as e:
        print(f"Error loading melodies: {e}")
        return False