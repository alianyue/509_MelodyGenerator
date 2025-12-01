import os
from collections import defaultdict

# Define scales
SCALES = {
    "C_major": ["C4", "D4", "E4", "F4", "G4", "A4", "B4"],
    "A_minor": ["A4", "B4", "C5", "D5", "E5", "F5", "G5"],
    "G_major": ["G4", "A4", "B4", "C5", "D5", "E5", "F#5"],
    "F_major": ["F4", "G4", "A4", "Bb4", "C5", "D5", "E5"],
    "D_minor": ["D4", "E4", "F4", "G4", "A4", "Bb4", "C5"]
}

def parse_notes_from_file(filepath):
    """
    Parse notes from a melody text file.
    """
    with open(filepath, "r") as file:
        return file.read().strip().split()

def group_files_by_scale(data_dir, scales, threshold=0.8, max_files=100):
    """
    Group melody files by their relevance to scales.

    Parameters:
        data_dir (str): Path to the directory containing melody files.
        scales (dict): Dictionary of scales and their notes.
        threshold (float): Minimum percentage of notes that must match the scale.
        max_files (int): Maximum number of files to include per scale.

    Returns:
        dict: A dictionary with scale names as keys and lists of file paths as values.
    """
    scale_groups = defaultdict(list)

    for filename in os.listdir(data_dir):
        filepath = os.path.join(data_dir, filename)
        if not os.path.isfile(filepath):
            continue

        notes = parse_notes_from_file(filepath)
        for scale_name, scale_notes in scales.items():
            matches = sum(1 for note in notes if note in scale_notes)
            if matches / len(notes) >= threshold:
                if len(scale_groups[scale_name]) < max_files:
                    scale_groups[scale_name].append(filepath)
                break  # Stop checking other scales once matched

    return scale_groups

import json
from collections import defaultdict

def train_bigram_model(note_sequences):
    """
    Train a bigram model based on note sequences.

    Parameters:
        note_sequences (list of list of str): A list of note sequences.

    Returns:
        dict: Bigram probabilities.
    """
    bigram_counts = defaultdict(lambda: defaultdict(int))
    for sequence in note_sequences:
        for i in range(len(sequence) - 1):
            bigram_counts[sequence[i]][sequence[i + 1]] += 1

    # Convert counts to probabilities
    bigram_probs = {
        note: {next_note: count / sum(next_notes.values()) for next_note, count in next_notes.items()}
        for note, next_notes in bigram_counts.items()
    }
    return bigram_probs

def save_bigram_model(bigram_model, output_path):
    """
    Save a trained bigram model to a JSON file.

    Parameters:
        bigram_model (dict): Bigram probabilities.
        output_path (str): Path to save the JSON file.
    """
    with open(output_path, "w") as file:
        json.dump(bigram_model, file, indent=4)

def train_and_save_models(scale_groups, output_dir):
    """
    Train and save bigram models for each scale.

    Parameters:
        scale_groups (dict): Dictionary of grouped file paths by scale.
        output_dir (str): Directory to save the trained models.
    """
    os.makedirs(output_dir, exist_ok=True)

    for scale_name, filepaths in scale_groups.items():
        note_sequences = [parse_notes_from_file(filepath) for filepath in filepaths]
        bigram_model = train_bigram_model(note_sequences)
        output_path = os.path.join(output_dir, f"bigram_model_{scale_name}.json")
        save_bigram_model(bigram_model, output_path)
        print(f"Trained and saved bigram model for {scale_name} at {output_path}")

import os

if __name__ == "__main__":
    # Absolute path for data directory
    DATA_DIR = os.path.join(os.getcwd(), "data", "bigramtraining")
    # Relative path for output directory
    OUTPUT_DIR = os.path.join(os.getcwd(), "models")  # Ensures it's in the current project folder

    # Step 1: Group files by scale
    scale_groups = group_files_by_scale(DATA_DIR, SCALES, threshold=0.8, max_files=100)

    # Step 2: Train and save bigram models
    train_and_save_models(scale_groups, OUTPUT_DIR)