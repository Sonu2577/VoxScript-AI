# VoxScript AI | Transcription Studio

A multilingual speech-to-text prototype for the Procucev hiring assignment. FastAPI, WebSocket, Faster-Whisper, SQLAlchemy, SQLite/PostgreSQL and vanilla HTML/CSS/JavaScript.

## Windows setup (PowerShell in VS Code)
Open the folder containing requirements.txt. Run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:WHISPER_MODEL="base"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

First startup downloads the multilingual model; wait for Application startup complete. Open http://127.0.0.1:8000 in Chrome, allow microphone access. Select language before recording, speak, pause, stop and wait for Saved. API docs: http://127.0.0.1:8000/docs. Stop with Ctrl+C. SQLite creates voxscript.db in the working directory. No Node or PostgreSQL installation is required locally.

## Architecture
Browser AudioWorklet sends 16 kHz mono PCM over WebSocket. Backend buffers utterances, produces partial drafts every 5 seconds and finalizes on 2 seconds of silence, 20 seconds maximum, or explicit stop. Faster-Whisper runs CPU int8 by default with beam search and VAD. Final text is stored through SQLAlchemy. The client waits for a done acknowledgment on stop. Dashboard provides history, search, create/edit/delete, copy, TXT export, recording timer and volume-driven animation.

## API
- GET /api/transcriptions (search, limit, offset)
- POST /api/transcriptions (text, language)
- GET / PUT / DELETE /api/transcriptions/{id}
- WS /ws/transcribe?language=auto|hi|en (PCM, flush; partial/final/done/error)

## Testing checklist
Test English, Hindi and mixed speech separately; record actual outputs and latency. Test manual create, read, edit, delete, search, copy, export, restart persistence and empty recordings. Verify microphone denial handling. No live audio tests are claimed by this package.

## Deployment
Dockerfile and Docker Compose are included. Docker Compose uses a local development PostgreSQL password; do not reuse it publicly. For cloud hosting configure DATABASE_URL with managed PostgreSQL credentials, sufficient CPU/RAM, HTTPS and WebSocket support. Model download/build requires internet. Use a persistent database. Do not publish private transcripts or credentials. Public demo currently has shared history and no authentication; add access control and rate limits before production use. GitHub and cloud deployment are not yet completed.

## Limitations
Chunked near-real-time recognition is not word-by-word streaming. Repeated partial inference may delay results on CPU. Auto mode detects a dominant language per utterance; mixed-language output and proper names may be inaccurate. The volume threshold is experimental. Waveform is a volume-driven visualization. Model weights and virtual environment are not bundled. Use WHISPER_MODEL=small for an optional accuracy/speed tradeoff after testing base.
