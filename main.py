#!/usr/bin/env python3
"""
Main entry point for the Melody Generator application.
This script orchestrates the melody generation, saving, loading, and playback workflow.
"""

import os
import sys
import subprocess
import numpy as np
from scipy.io import wavfile

from input_handler import handle_user_input
from melody_generator import generate_melody
from melody_player import generate_sine
from notes_library import get_note_frequency
from save_load import save_melodies, load_melodies


def generate_audio_file(melody, output_path="output/generated_melody.wav", fs=8000):
    """
    Generate and save a melody as a WAV audio file.

    Parameters:
        melody (list): A list of tuples where each tuple contains:
                       - A single note (e.g., "C4") or a list of notes (chord).
                       - The duration (float) in seconds.
        output_path (str): Path to save the WAV file.
        fs (int): Sampling frequency in Hz (default: 8000).

    Returns:
        bool: True if successful, False otherwise.
    """
    try:
        # Ensure the output directory exists
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        # Generate waveform
        waveform = np.concatenate([
            sum(
                generate_sine(get_note_frequency(note) or 0.0, duration, fs)
                for note in (notes if isinstance(notes, list) else [notes])
            )
            for notes, duration in melody
        ])

        # Normalize to int16
        max_val = np.max(np.abs(waveform))
        if max_val > 0:
            waveform = np.int16(waveform / max_val * 32767)
        else:
            waveform = np.int16(waveform)

        # Save as WAV file
        wavfile.write(output_path, fs, waveform)
        print(f"✓ Audio file saved: {output_path}")
        return True

    except Exception as e:
        print(f"✗ Error saving audio file: {e}")
        return False


def play_audio_file(file_path):
    """
    Play an audio file using the system's default audio player.

    Parameters:
        file_path (str): Path to the audio file to play.

    Returns:
        bool: True if playback was initiated, False otherwise.
    """
    if not os.path.exists(file_path):
        print(f"✗ Audio file not found: {file_path}")
        return False

    try:
        # Detect OS and use appropriate command
        if sys.platform == "darwin":  # macOS
            subprocess.run(["afplay", file_path], check=True)
        elif sys.platform == "linux":  # Linux
            subprocess.run(["paplay", file_path], check=True)
        elif sys.platform == "win32":  # Windows
            os.startfile(file_path)
        else:
            print(f"✗ Audio playback not supported on this platform: {sys.platform}")
            return False

        print(f"✓ Playing audio: {file_path}")
        return True

    except (subprocess.CalledProcessError, FileNotFoundError):
        # System player failed or wasn't found — try Python fallback using simpleaudio
        try:
            import simpleaudio as sa

            try:
                wave_obj = sa.WaveObject.from_wave_file(file_path)
                play_obj = wave_obj.play()
                print(f"✓ Playing audio via simpleaudio: {file_path}")
                play_obj.wait_done()
                return True
            except Exception as e:
                print(f"✗ simpleaudio failed to play the file: {e}")
                print(f"  You can manually play the audio file: {file_path}")
                return False

        except ImportError:
            print("✗ No suitable audio player found and 'simpleaudio' is not installed.")
            print("  Install it with: pip install simpleaudio")
            print(f"  Or manually play the audio file: {file_path}")
            return False


def main():
    """
    Main workflow: Get user input, generate melody, save, and play.
    """
    print("=" * 60)
    print("Welcome to the Melody Generator!")
    print("=" * 60)

    try:
        # Step 1: Get user input
        print("\n[Step 1] Gathering user preferences...\n")
        user_input = handle_user_input()

        # Step 2: Generate melody
        print("\n[Step 2] Generating melody...\n")
        generated_melody = generate_melody(user_input)
        print("\nGenerated Melody:")
        for i, (notes, duration) in enumerate(generated_melody, 1):
            print(f"  {i}. Notes: {notes}, Duration: {duration}s")

        # Step 3: Save melody data to text file
        print("\n[Step 3] Saving melody data...\n")
        melody_data_path = "data/generated_melodies.txt"
        if save_melodies([generated_melody], melody_data_path):
            print(f"✓ Melody data saved to: {melody_data_path}")
        else:
            print(f"✗ Failed to save melody data to: {melody_data_path}")

        # Step 4: Generate and save audio file
        print("\n[Step 4] Generating audio file...\n")
        audio_output_path = "output/generated_melody.wav"
        if generate_audio_file(generated_melody, audio_output_path):
            pass  # Message already printed in generate_audio_file
        else:
            print("⚠ Audio generation failed, skipping playback")
            return

        # Step 5: Play audio
        print("\n[Step 5] Playing audio...\n")
        play_audio_file(audio_output_path)

        # Step 6: Summary
        print("\n" + "=" * 60)
        print("Demo Summary:")
        print(f"  - Melody Scale: {user_input['scale_name']}")
        print(f"  - Melody Length: {user_input['melody_length']} notes")
        print(f"  - Chords Included: {'Yes' if user_input['need_chords'] else 'No'}")
        print(f"  - Bigram Model Used: {'Yes' if user_input['use_bigram'] else 'No'}")
        print(f"  - Data File: {melody_data_path}")
        print(f"  - Audio File: {audio_output_path}")
        print("=" * 60)
        print("Thank you for using the Melody Generator!\n")

    except KeyboardInterrupt:
        print("\n\n✗ User interrupted the process")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ An unexpected error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
