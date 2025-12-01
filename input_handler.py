import random
from notes_library import get_scale_notes, list_scales

def get_user_scale():
    """
    Get the user-specified scale or randomize if no input is provided.

    Returns:
        list: A list of notes in the selected scale.
        str: The name of the selected scale.
    """
    print("Please enter a scale name (e.g., C_major, A_minor). Leave blank to randomize:")
    user_input = input().strip()
    available_scales = list_scales()  # Get available scale names from notes_library

    if user_input in available_scales:
        print(f"Scale selected: {user_input}")
        return get_scale_notes(user_input), user_input
    else:
        random_scale = random.choice(available_scales)
        print(f"No valid scale entered. Randomizing... Selected scale: {random_scale}")
        return get_scale_notes(random_scale), random_scale


def get_user_requirements():
    """
    Get the user-specified melody length, chord requirement, and bigram mode.

    Returns:
        int: Length of the melody.
        bool: Whether chords are needed.
        bool: Whether to use the bigram model for melody generation.
    """
    print("Enter the length of the melody (default is 8):")
    length_input = input().strip()
    melody_length = int(length_input) if length_input.isdigit() else 8

    print("Do you want to include chords? (y/n, default is 'n'):")
    chord_input = input().strip().lower()
    need_chords = chord_input == "y"

    print("Do you want to use the bigram model for melody generation? (y/n, default is 'n'):")
    bigram_input = input().strip().lower()
    use_bigram = bigram_input == "y"

    return melody_length, need_chords, use_bigram


def get_initial_note(scale_notes):
    """
    Get the user-specified initial note or randomize if no input is provided.

    Parameters:
        scale_notes (list): Notes in the selected scale.

    Returns:
        str: The initial note to start the melody.
    """
    print(f"Choose an initial note from the scale {scale_notes}. Leave blank to randomize:")
    initial_note = input().strip()

    if initial_note in scale_notes:
        print(f"Initial note selected: {initial_note}")
        return initial_note
    else:
        random_note = random.choice(scale_notes)
        print(f"No valid note entered. Randomizing... Selected initial note: {random_note}")
        return random_note


def handle_user_input():
    """
    Handle all user inputs, including scale selection, melody requirements, initial note, and bigram mode.

    Returns:
        dict: A dictionary containing all user inputs.
    """
    print("Welcome to the Melody Generator!")
    
    # Step 1: Get scale
    scale_notes, scale_name = get_user_scale()

    # Step 2: Get melody length, chord requirement, and bigram mode
    melody_length, need_chords, use_bigram = get_user_requirements()

    # Step 3: Get initial note
    initial_note = get_initial_note(scale_notes)

    print("\nUser Input Summary:")
    print(f"  Scale: {scale_name}")
    print(f"  Melody Length: {melody_length}")
    print(f"  Chords Needed: {'Yes' if need_chords else 'No'}")
    print(f"  Initial Note: {initial_note}")
    print(f"  Bigram Model: {'Yes' if use_bigram else 'No'}")

    return {
        "scale_name": scale_name,
        "scale_notes": scale_notes,
        "melody_length": melody_length,
        "need_chords": need_chords,
        "initial_note": initial_note,
        "use_bigram": use_bigram
    }