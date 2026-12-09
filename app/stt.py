"""Self-hosted speech-to-text using faster-whisper (open source, CTranslate2).

Whisper supports multilingual speech; code-switching accuracy varies.
"""
import os
from threading import Lock
import numpy as np

MODEL_SIZE = os.getenv("WHISPER_MODEL", "base")  # tiny|base|small|medium|large-v3
_model = None
_lock = Lock()



def get_model():
    global _model
    with _lock:
        if _model is None:
            from faster_whisper import WhisperModel
            _model = WhisperModel(
                MODEL_SIZE,
                device=os.getenv("WHISPER_DEVICE", "cpu"),
                compute_type=os.getenv("WHISPER_COMPUTE", "int8"),
            )
    return _model


def transcribe(pcm16: bytes, language: str = "auto") -> tuple[str, str]:
    audio = np.frombuffer(pcm16, dtype=np.int16).astype(np.float32) / 32768.0
    segments, info = get_model().transcribe(
        audio,
        language=None if language == "auto" else language,
        task="transcribe",
        initial_prompt=None,
        beam_size=3,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500},
        condition_on_previous_text=False,
    )
    text = " ".join(s.text.strip() for s in segments).strip()
    return text, info.language
