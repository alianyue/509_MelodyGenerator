---

# **509 Melody Generator**

This project implements a melody generator that uses a bigram model to create melodies based on user-defined scales and other parameters. The generator can play melodies using a sine wave generator and save or load melodies in text format.

---

## **Features**
- Input a musical scale (e.g., C major) and specify parameters such as:
- Melody length
- Whether chords are included
- An optional initial note (or start randomly if not provided)
- Generate melodies using a **bigram model**.
- Play melodies with a sine wave generator.
- Save generated melodies in `.txt` format or load previously saved melodies.

---

## **Directory Structure**
```
509A_project/
│
├── main.py                              # Main entry point - command-line interface
├── __init__.py                          # Package initialization
│
├── Core Modules (Music Generation & Playback)
├── input_handler.py                     # Handles user input and scale selection
├── melody_generator.py                  # Melody generation using bigram models
├── melody_player.py                     # Sine wave generator and audio playback
├── notes_library.py                     # Note frequencies and scale definitions
├── bigram_trainer.py                    # Bigram model training utilities
├── save_load.py                         # Save/load melodies in text format
│
├── data/                                # Data and training files
│ ├── melodies.txt                       # Saved melody data
│ ├── generated_melodies.txt             # Recently generated melodies
│ ├── demo_melodies.txt                  # Demo melody samples
│ └── bigramtraining/                    # Training data for bigram models
│     └── (*.txt files from NES games)
│
├── models/                              # Pre-trained bigram models
│ ├── bigram_model_c_major.json
│ ├── bigram_model_a_minor.json
│ ├── bigram_model_g_major.json
│ ├── bigram_model_f_major.json
│ └── bigram_model_d_minor.json
│
├── output/                              # Generated audio output
│ └── generated_melody.wav               # Latest generated WAV file
│
├── tests/                               # Unit tests
│ ├── __init__.py
│ ├── test_input_handler.py
│ ├── test_melody_generator.py
│ ├── test_melody_player.py
│ ├── test_notes_library.py
│ └── test_save_load.py
│
├── melody_generator_demo.ipynb          # Jupyter Notebook interactive demo
├── requirements.txt                     # Python dependencies
├── README.md                            # Project documentation (this file)
└── .gitignore                           # Git ignore rules
```

---

## **How It Works**
1. **Input Parameters**:
- Specify the scale (e.g., `C major`) and melody length.
- Optionally provide an initial note; otherwise, a random starting note is chosen.

2. **Bigram Model**:
- The bigram model learns note transitions and generates melodies based on the input scale.

3. **Generate Output**:
- The generated melody is represented as a list of notes, e.g.,:
```
['F4', 'A4', 'A#4', 'D5', 'A#4', 'D5', 'F5']
```

4. **Play Melody**:
- The sine wave generator plays the melody.

5. **Save/Load Melodies**:
- Save melodies to `.txt` files or load previously saved files into the program.

---

## **Setup Instructions**

### **Requirements**
- Python 3.7 or later
- Required libraries (install via `requirements.txt`):
```bash
pip install -r requirements.txt
```

### **Run the Project**
1. Clone the repository:
```bash
git clone https://github.com/alianyue/509_MelodyGenerator.git
cd 509_MelodyGenerator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the main program:
```bash
python main.py
```

**Audio Output**:
- The program will generate a WAV audio file at `output/generated_melody.wav`
- On macOS, the audio will automatically play after generation
- On Linux, you need `paplay` installed
- On Windows, the audio file will open in the default media player
- Melody data is also saved as text at `data/generated_melodies.txt`

---
### User Guide

Below is a detailed user guide explaining the input you will encounter during interaction and what inputs are valid for each.

---

#### **1. Input a Scale**

**Question**:
`Please enter a scale name (e.g., C_major, A_minor). Leave blank to randomize:`

**What you can input**:
- **Valid Scale Names**:
You can input any scale name defined in `notes_library.py`. Examples include:
- `C_major`
- `A_minor`
- `G_major`
- `F_major`
- `D_minor`
(Refer to the `SCALES` variable in the library for a complete list.)

- **Leave Blank**:
If you leave this blank, the program will randomly select a scale from the library.

**Processing Logic**:
- If the entered scale name is valid, the program will use the selected scale.
- If the input is invalid or blank, the program will randomize and select a scale.

---

#### **2. Input Melody Length and Chord Requirement**

**Question 1**:
`Enter the length of the melody (default is 8):`

**What you can input**:
- **A Specific Number**:
Enter a positive integer to specify the length of the melody. Examples:
- `4`
- `16`
- `32`

- **Leave Blank**:
If left blank, the program will default to a melody length of `8`.

**Question 2**:
`Do you want to include chords? (y/n, default is 'n'):`

**What you can input**:
- **`y` or `Y`**:
Indicates that you want chords included in the melody.

- **`n` or `N`**:
Indicates that the melody should only include single notes without chords.

- **Leave Blank**:
If left blank, the program will default to `n` (no chords).

---

#### **3. Input Initial Note**

**Question**:
`Choose an initial note from the scale [...]. Leave blank to randomize:`

**What you can input**:
- **Note Names**:
Input any valid note from the selected scale. For example:
- If the scale is `C_major`, valid inputs include: `C4`, `D4`, `E4`, `F4`, `G4`, `A4`, `B4`.

- **Leave Blank**:
If left blank, the program will randomly select a starting note from the scale.

**Processing Logic**:
- If the entered note is valid and belongs to the scale, it will be used as the starting note.
- If the note is invalid or blank, the program will randomize and select a note from the scale.

---

#### **4. Input Melody Generation Mode**

**Question**:
`Do you want to use the bigram model for melody generation? (y/n, default is 'n'):`

**What you can input**:
- **`y` or `Y`**:
Indicates that the program will use the **bigram model** tailored to the selected scale to generate the melody. This ensures that the melody follows patterns observed in the training data.

- **`n` or `N`**:
Indicates that the program will generate the melody using a **randomized approach** (notes chosen randomly from the selected scale).

- **Leave Blank**:
If left blank, the program will default to `n` (randomized melody generation).

**Processing Logic**:
- If `y` is selected, the program will:
1. Load the pre-trained bigram model for the selected scale (e.g., `bigram_model_C_major.json`).
2. Generate a melody based on the probabilities in the bigram model.
- If `n` is selected or left blank, the program will generate a melody with notes randomly picked from the selected scale.

---

### Example Interaction

Here is a complete example interaction to help users understand how to answer each question:

1. **Select a Scale**
```
Please enter a scale name (e.g., C_major, A_minor). Leave blank to randomize:
>> D_minor
```
(The user chooses the D Minor scale.)

2. **Input Melody Length and Chord Requirement**
```
Enter the length of the melody (default is 8):
>> 12
Do you want to include chords? (y/n, default is 'n'):
>> y
```
(The user requests a 12-note melody with chords.)

3. **Choose an Initial Note**
```
Choose an initial note from the scale ['D4', 'E4', 'F4', 'G4', 'A4', 'Bb4', 'C5']. Leave blank to randomize:
>> F4
```
(The user selects F4 as the starting note.)

4. **Select Melody Generation Mode**
```
Do you want to use the bigram model for melody generation? (y/n, default is 'n'):
>> y
```
(The user requests to use the bigram model for melody generation.)

**Final Output**:
```
User Input Summary:
Scale: D_minor
Melody Length: 12
Chords Needed: Yes
Initial Note: F4
Generation Mode: Bigram Model
```

---

### Notes

1. **Scale and Note Validity**:
Users can only input scales and notes defined in `notes_library.py`. If an invalid name is entered, the program will randomize the selection.

2. **Default Values**:
If the user does not provide input:
- Scale: Randomly selected.
- Melody Length: Defaults to 8.
- Chords: Defaults to "no" (only single notes).
- Initial Note: Randomly selected from the scale.
- Generation Mode: Defaults to "randomized melody generation."

3. **Error Handling**:
If invalid data is entered (e.g., non-numeric melody length or invalid notes), the program will automatically adjust to default or random values.

4. **Bigram Models**:
Ensure that the pre-trained bigram models are available in the `models/` directory. If the model for the selected scale is missing, the program will fall back to randomized melody generation.

---


## **Usage Examples**
1. Specify a scale and generate a melody:
- Example input:
```plaintext
Scale: C major
Melody length: 8
Initial note: C4
```
- Example output:
```plaintext
Generated melody: ['C4', 'E4', 'G4', 'F4', 'A4', 'C5', 'E5', 'G5']
```

2. Save the melody:
- The melody is saved in `.txt` format under `data/saved_melodies/`.

3. Load a saved melody:
- Load it back into the program for playback or modification.

---

## **Testing**
Unit tests have been implemented for all major components. Run the tests as follows:

```bash
python -m unittest discover tests
```

---

## **Future Improvements**
- Add support for advanced models (e.g., Markov chains or LSTM).
- Improve melody playback with richer sound synthesis.
- Add a GUI for user-friendly interaction.
- Support more file formats for saving/loading melodies.

---

## **Author**
This project is part of the coursework for TECHIN509 (Fall 2025) by Yewen Zhou(and AI agent).