"""Turn raw recordings into log-mel spectrograms (the neural network input).

Run from the project root:  python -m src.features

Reads   data/raw/<name>/<file>.wav|.mp3
Writes  data/processed/<name>/<file>.npy   (shape: N_MELS x frames)
"""
from pathlib import Path

import librosa
import numpy as np

SAMPLE_RATE = 16000  # every clip is resampled to this rate
N_FFT = 1024         # window size of the Fourier transform
HOP_LENGTH = 256     # step between frames (16 ms at 16 kHz)
N_MELS = 80          # frequency bands per frame
TOP_DB = 30          # parts 30 dB below the peak count as silence

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
AUDIO_EXTENSIONS = {".wav", ".flac", ".ogg", ".mp3"}


def load_audio(path):
    """Load a clip as 16 kHz mono and trim the silence at both ends."""
    audio, _ = librosa.load(path, sr=SAMPLE_RATE, mono=True)
    audio, _ = librosa.effects.trim(audio, top_db=TOP_DB)
    return audio


def log_mel(audio):
    """Log-mel spectrogram of a clip, shape (N_MELS, frames)."""
    mel = librosa.feature.melspectrogram(
        y=audio, sr=SAMPLE_RATE, n_fft=N_FFT,
        hop_length=HOP_LENGTH, n_mels=N_MELS, power=1.0,
    )
    return np.log(np.clip(mel, 1e-5, None)).astype(np.float32)


def process_dataset(raw_dir=RAW_DIR, out_dir=PROCESSED_DIR):
    """Convert every clip in raw_dir/<name>/ and save it as .npy."""
    count = 0
    for path in sorted(Path(raw_dir).glob("*/*")):
        if path.suffix.lower() not in AUDIO_EXTENSIONS:
            continue
        out_path = Path(out_dir) / path.parent.name / f"{path.stem}.npy"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        np.save(out_path, log_mel(load_audio(path)))
        count += 1
    print(f"Saved {count} spectrograms to {out_dir}")


if __name__ == "__main__":
    process_dataset()