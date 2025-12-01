from notes_library import get_note_frequency
import numpy as np
from IPython.display import Audio

def generate_sine(frequency, duration, fs=8000):
    """
    Generate a sine wave for a given frequency and duration.
    """
    if frequency == 0.0:  # Rest (silence)
        return np.zeros(int(fs * duration))
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    return 0.5 * np.sin(2 * np.pi * frequency * t)

def play_melody(melody, fs=8000):
    """
    Play a melody based on note and duration tuples. Supports chords (multiple notes played simultaneously).

    Parameters:
        melody (list): A list of tuples where each tuple contains:
                       - A single note (e.g., "C4") or a list of notes (chord, e.g., ["C4", "E4", "G4"]).
                       - The duration (float) in seconds.
        fs (int): Sampling frequency in Hz (default: 8000).

    Returns:
        IPython.display.Audio: An audio object that can be played in Jupyter Notebook.
    """
    waveform = np.concatenate([
        sum(
            generate_sine(get_note_frequency(note) or 0.0, duration, fs)
            for note in (notes if isinstance(notes, list) else [notes])
        )
        for notes, duration in melody
    ])
    waveform = np.int16(waveform / np.max(np.abs(waveform)) * 32767)  # Normalize
    return Audio(data=waveform, rate=fs)