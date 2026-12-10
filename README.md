# speech-voice-conversion

# Speech Voice Conversion

A lightweight, CPU-friendly speech voice conversion project built with Python, PyTorch, Keras, Librosa and SoundFile.

## Getting Started

Follow these instructions to set up the project on your local machine.

### 1. Prerequisites

Before cloning the project, make sure you have:

- Python installed.
- Git installed.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) installed.

**Install uv:**

Linux / macOS:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux only:** Install the audio backend:

```bash
sudo apt update
sudo apt install -y libsndfile1
```

### 2. Clone the Repository

```bash
git clone https://github.com/khaliljabour4/speech-voice-conversion.git

cd speech-voice-conversion
```

### 3. Create a Virtual Environment

```bash
uv venv
```

### 4. Activate the Environment

Linux / macOS:
```bash
source .venv/bin/activate
```

Windows (PowerShell):
```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

Install all required libraries from `requirements.txt`:

```bash
uv pip install -r requirements.txt
```

### 6. Test the Installation

Open the project in VS Code:

```bash
code .
```

1. Open `voice_conversion.ipynb`.
2. Click **Select Kernel**.
3. Select **Python Environments**.
4. Choose the project's `.venv` environment.
5. Run the following test cell:

```python
import torch
import torchaudio
import librosa
import soundfile

print("Environment ready!")
print("PyTorch version:", torch.__version__)
```

## Project Structure

```text
speech-voice-conversion/
│
├── data/
│   ├── raw/          # Original audio files
│   └── processed/    # Processed audio features
│
├── models/           # Saved model weights
├── src/              # Source code
│
├── voice_conversion.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `data/` and `models/` directories may contain large files that are not tracked by Git. Share datasets and trained weights separately when necessary.

## Team Workflow

- Always activate the virtual environment before working.
- Install new dependencies using `uv pip install package-name`.
- Update `requirements.txt` whenever dependencies change.
- Do not commit `.venv/` to Git.