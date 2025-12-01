import json
import random
from itertools import cycle

def load_bigram_model(scale_name):
    """
    Load a pre-trained bigram model for the specified scale.

    Parameters:
        scale_name (str): The name of the scale (e.g., "C_major").

    Returns:
        dict: The bigram probabilities loaded from the JSON file.
    """
    try:
        filepath = f"models/bigram_model_{scale_name.lower()}.json"
        with open(filepath, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: Bigram model for {scale_name} not found. Falling back to random generation.")
        return None


def generate_melody_bigram(bigram_model, initial_note, melody_length, durations):
    """
    Generate a melody using a bigram model and assign durations.

    Parameters:
        bigram_model (dict): The bigram probabilities for the scale.
        initial_note (str): The initial note to start the melody.
        melody_length (int): The desired length of the melody.
        durations (list): A list of possible durations for each note.

    Returns:
        list: A list of tuples where each tuple contains a note and its duration.
    """
    melody = [(initial_note, random.choice(durations))]
    current_note = initial_note

    for _ in range(melody_length - 1):
        next_note_probs = bigram_model.get(current_note, None)
        if next_note_probs:
            next_note = random.choices(
                list(next_note_probs.keys()),
                weights=next_note_probs.values()
            )[0]
        else:
            # If no next note is found, stop the melody
            print(f"Warning: No transitions found for {current_note}. Ending melody early.")
            break
        melody.append((next_note, random.choice(durations)))
        current_note = next_note

    return melody


def generate_melody_random(scale_notes, initial_note, melody_length, durations):
    """
    Generate a melody by randomly selecting notes from the scale and assign durations.

    Parameters:
        scale_notes (list): Notes in the selected scale.
        initial_note (str): The initial note to start the melody.
        melody_length (int): The desired length of the melody.
        durations (list): A list of possible durations for each note.

    Returns:
        list: A list of tuples where each tuple contains a note and its duration.
    """
    melody = [(initial_note, random.choice(durations))]
    melody.extend(
        [(random.choice(scale_notes), random.choice(durations)) for _ in range(melody_length - 1)]
    )
    return melody


def add_chords_to_melody(melody, scale_notes):
    """
    Add chords to a melody by appending triads based on the melody's notes.

    Parameters:
        melody (list): The melody to which chords will be added. Each element includes a note and duration.
        scale_notes (list): Notes in the selected scale.

    Returns:
        list: A list of tuples where each tuple contains a note, its duration, and its corresponding chord.
    """
    chords = []
    for note, duration in melody:
        # Find the index of the current note in the scale
        if note in scale_notes:
            note_index = scale_notes.index(note)
            # Create a triad (current note, third, fifth)
            triad = [
                note,
                scale_notes[(note_index + 2) % len(scale_notes)],  # Third
                scale_notes[(note_index + 4) % len(scale_notes)]   # Fifth
            ]
            chords.append((note, duration, triad))
        else:
            # If the note is not in the scale, append it without a chord
            chords.append((note, duration, [note]))

    return chords

def generate_melody(user_input):
    """
    Generate a melody based on user input, optionally using a bigram model, adding chords, and including durations.

    Parameters:
        user_input (dict): A dictionary containing user inputs:
            - scale_name (str): The name of the scale.
            - scale_notes (list): The notes in the scale.
            - melody_length (int): The length of the melody.
            - need_chords (bool): Whether chords are needed.
            - initial_note (str): The initial note.
            - use_bigram (bool): Whether to use a bigram model.

    Returns:
        list: The generated melody formatted as a list of (note(s), duration) tuples.
    """
    scale_name = user_input["scale_name"]
    scale_notes = user_input["scale_notes"]
    melody_length = user_input["melody_length"]
    need_chords = user_input["need_chords"]
    initial_note = user_input["initial_note"]
    use_bigram = user_input["use_bigram"]

    # Define possible durations for notes (e.g., quarter, half, whole notes)
    durations = [0.25, 0.5, 1.0, 2.0]  # Quarter, half, whole, double whole notes

    # Step 1: Load the bigram model if required
    bigram_model = None
    if use_bigram:
        bigram_model = load_bigram_model(scale_name)

    # Step 2: Generate the melody
    if use_bigram and bigram_model:
        melody = generate_melody_bigram(bigram_model, initial_note, melody_length, durations)
    else:
        melody = generate_melody_random(scale_notes, initial_note, melody_length, durations)

    # Step 3: Add chords if required
    if need_chords:
        melody_with_chords = add_chords_to_melody(melody, scale_notes)
        print("\nGenerated Melody with Chords and Durations:")
        for note, duration, chord in melody_with_chords:
            print(f"Note: {note}, Duration: {duration}, Chord: {chord}")
        # Return melody formatted for playback
        return [(chord, duration) for note, duration, chord in melody_with_chords]

    print("\nGenerated Melody with Durations:")
    for note, duration in melody:
        print(f"Note: {note}, Duration: {duration}")
    # Return melody formatted for playback
    return melody